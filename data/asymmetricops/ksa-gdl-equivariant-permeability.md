# asymmetricOps/ksa-gdl-equivariant-permeability

## Resumen

`ksa-gdl-equivariant-permeability` es un conjunto de modelos de aprendizaje profundo geométrico (GDL) publicados por asymmetricOps que predicen el tensor de permeabilidad completo (matriz simétrica 3x3, en unidades de vóxel al cuadrado) de un volumen de roca porosa 3D a partir de su geometría de poros. El problema es relevante porque la permeabilidad es el parámetro que controla el flujo en medios porosos y en la práctica determinarla por simulación directa (Navier-Stokes, LBM) es costoso; estos modelos aprenden a aproximarla en milisegundos.

El repositorio incluye cinco variantes comparadas: `cnn3d` (convolucional 3D, 1,78 M de parámetros), `e3nn_porenet` (164.760 parámetros), `fabric_gnn` (145.923 parámetros), `e3nn_surface` (77.733 parámetros) y dos baselines analíticos sin parámetros (`predict_mean_log_tensor` y `kozeny_carman_fit_isotropic`). Las tres variantes e3nn y la GNN son estrictamente equivariantes a E(3), con error de equivarianza 0,000000 frente al cubo O24 y a SO3.

Todo el entrenamiento se realizó sobre datos sintéticos (roca generada por campos aleatorios gaussianos) en una única GPU Tesla T4, con 2400 volúmenes de entrenamiento, 296 de validación y 304 de test. El modelo y los datos son reproducibles desde el propio repositorio (`train.py`), y el repo pesa 0,0 GB (solo safetensors, config.json y el script de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: CNN 3D (cnn3d), red neuronal de grafo equivariante e3nn (e3nn_porenet, e3nn_surface, fabric_gnn); baselines analíticos sin parametros |
| Parametros totales | 1.782.918 (cnn3d), 164.760 (e3nn_porenet), 145.923 (fabric_gnn), 77.733 (e3nn_surface), 0 (baselines) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada fija de vóxeles 64^3 y salida tensor 3x3 |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo numerico, sin entrada de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`<variant>/model.safetensors` + `<variant>/config.json`) |

## Arquitectura y entrenamiento

El conjunto propone dos familias de modelos geométricos: por un lado una CNN 3D como referencia no equivariante (1,78 M de parámetros) y, por otro, redes equivariantes a E(3) implementadas sobre e3nn y una red de grafos (fabric_gnn) que opera sobre la geometría de poros superficial. El tensor de permeabilidad es un tensor simétrico de orden 2; una red equivariante garantiza por construcción que si se rota la roca de entrada en O(24) (grupo del cubo) o en SO(3), la salida rota como `R K R^T`, mientras que la CNN debe aprender la invarianza desde los datos. Las tres variantes equivariantes tienen error de equivarianza 0,000000 frente a la CNN, que ronda 0,29 (O24) y 0,44 (SO3).

Los datos son sintéticos: rocas 64^3 generadas como campos aleatorios gaussianos periódicos con covarianza gaussiana, longitudes de correlación base ~U(0.045, 0.08) con estiramiento exponencial U(-0.35, 0.8) por eje en un marco ortonormal aleatorio, y umbralizadas a porosidades ~U(0.17, 0.36). Las etiquetas se obtienen mediante homogeneización darciana periódica con conductividad local de Poiseuille 0,75·(d-0,5)^2 (d = distancia euclídea al sólido, en vóxeles), discretización de volúmenes finitos de 7 puntos, medias armónicas en las caras y un solver Jacobi-PCG en lote (tolerancia 1e-5). Es una aproximación proxy a la permeabilidad de Stokes, no una solución LBM o Navier-Stokes. Las rocas se descartan antes del split si `lambda_min(K) <= 2e-4` o el residuo del CG es `>= 1e-3`; el split es por roca completa (sin parches compartidos entre conjuntos): 2400 train, 296 val, 304 test, con 245 rocas rechazadas. El entrenamiento completo se ejecutó en una Tesla T4 con semilla 20261123, 13416 s en total (3313 s de generación de datos y etiquetas). No se reporta RLHF, DPO ni ningún tipo de ajuste por preferencias (no aplica a un modelo de regresión).

## Capacidades

- Predicción de la permeabilidad como tensor simétrico 3x3 (3 valores propios y 3 orientaciones de eje) a partir de un volumen de vóxeles 64^3.
- Predicción de la media del logaritmo de la permeabilidad (`R^2` en escala log10) y de la orientación principal del tensor (error angular en grados).
- Equivarianza exacta a O(24) (grupo del cubo) y a SO(3) en las variantes e3nn y fabric_gnn; la CNN3D no es equivariante.
- Invarianza a rotaciones reextraídas: la variante `equiv_err_O24_reextracted` (en `results.json`) reejecuta la extracción de grafo sobre los volúmenes rotados, de modo que se evalúa el pipeline completo.
- Inferencia puramente numérica: no hay texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Reproducibilidad: `train.py` genera los datos y entrena los modelos; la reconstrucción se hace con `train.build_model(config)` y la carga con `safetensors.torch.load_file`.
- Selección de modelo por variante: el usuario puede elegir entre maximizar la precisión (`e3nn_surface` o el CNN3D) o minimizar el coste de entrenamiento e inferencia (`fabric_gnn`).

## Casos de uso

- Estimación rápida de permeabilidad en cribado de materiales: dado un volumen binario de poros, las variantes e3nn devuelven el tensor completo con error relativo ~0,31 en test; útil para filtrar miles de muestras antes de recurrir a LBM o Navier-Stokes.
- Caracterización de anisotropía de roca sintética (rocas generadas por GRF): el error angular mediano de 11,4–12,2 grados de `e3nn_surface`/`cnn3d` permite aproximar la dirección de los ejes principales de permeabilidad, algo que el ajuste isotrópico de Kozeny-Carman no puede hacer (error angular 62 grados).
- Generación de datasets etiquetados: `train.py` implementa el generador GRF y el solver Darcy-Poiseuille; se puede reutilizar para producir pares volumen-tensor a demanda en un rango de porosidades 0,17–0,36 y longitudes de correlación 0,045–0,08.
- Comparación de arquitecturas y test de que la equivarianza ayuda: el repositorio incluye `cnn3d` y los tres modelos equivariantes con el mismo split de test, por lo que sirve como banco de pruebas para validar que una red equivariante se aproxima a la precisión de una CNN con ~23× menos parámetros (164.760 frente a 1.782.918).
- Uso embebido en pipelines de simulación: al ser safetensors (77–165 kB para las variantes e3nn y fabric_gnn), se puede incorporar en scripts de Python/CUDA y ejecutar con el solver como verificación posterior para los volúmenes con residuo CG alto.
- Ajuste de la sensibilidad a rotaciones del cubo: la variante `e3nn_surface` es útil cuando la roca se va a analizar en marcos de referencia arbitrarios; su error de equivarianza es nulo tanto en O24 como en SO3, lo que permite usar los ejes del tensor directamente como salida física.
- Propósito educativo en GDL: el repositorio es una referencia compacta para comparar CNN versus redes equivariantes sobre un problema con simetría física explícita.

## Benchmarks y rendimiento

Métricas en test del propio repositorio (conjunto sintético, 304 rocas). `equiv err` es la media de `||f(g x) - R f(x) R^T||_F / ||f(x)||_F` sobre rocas de test con una rotación aleatoria.

| Modelo | Params | Err. tensor rel. (media) | R^2 log10 media-k | R^2 log-tensor | Err. eje (deg, mediana) | Equiv. err O24 | Equiv. err SO3 | Err. rel. en test rotado O24 | Entrenamiento (s) |
|---|---|---|---|---|---|---|---|---|---|
| cnn3d | 1.782.918 | 0,3030 | 0,9527 | 0,8577 | 11,42 | 0,295174 | 0,444619 | 0,3064 | 5386 |
| e3nn_porenet | 164.760 | 0,3668 | 0,9278 | 0,8053 | 17,83 | 0,000000 | 0,000000 | 0,3668 | 962 |
| fabric_gnn | 145.923 | 0,3707 | 0,9386 | 0,7934 | 19,04 | 0,000000 | 0,000000 | 0,3707 | 242 |
| e3nn_surface | 77.733 | 0,3155 | 0,9524 | 0,8531 | 12,22 | 0,000000 | 0,000000 | 0,3155 | 3356 |
| predict_mean_log_tensor | 0 | 1,2017 | -0,0382 | -0,0024 | 61,48 | 0,021764 | 0,022204 | 1,2013 | 0 |
| kozeny_carman_fit_isotropic | 0 | 0,4857 | 0,9475 | 0,6638 | 62,04 | 0,000000 | 0,000000 | 0,4857 | 0 |

No se ejecutó test fuera de distribución: la card indica que los datos DeePore no se pudieron cargar.

## Requisitos de hardware

- GPU utilizada en entrenamiento: Tesla T4, un único dispositivo; tiempo total 13416 s (incluye 3313 s de generación de datos y etiquetas).
- VRAM de inferencia: no disponible explícitamente. Por tamaño de pesos (77–165 kB en las variantes e3nn/fabric_gnn; 1,78 M de parámetros en `cnn3d`), los modelos caben en cualquier GPU consumer; la demanda real viene de los volúmenes 64^3 (262.144 vóxeles) y de la extracción de grafo, no de los pesos.
- GPU recomendadas/os: cualquier GPU con suficiente memoria para el lote de volúmenes; el autor solo reporta Tesla T4. No hay datos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: sí, las variantes e3nn/fabric_gnn con holgura; `cnn3d` requiere más memoria por los mapas de activación 3D.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y `train.build_model(config)`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables, el modelo no es de texto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Arquitectura | Err. tensor rel. | R^2 log-tensor | Equivarianza | Licencia |
|---|---|---|---|---|---|---|
| cnn3d (este repo) | 1.782.918 | CNN 3D | 0,3030 | 0,8577 | No estricta (0,295 en O24) | CC-BY-4.0 |
| e3nn_surface (este repo) | 77.733 | e3nn equivariante | 0,3155 | 0,8531 | Exacta (O24 y SO3) | CC-BY-4.0 |
| fabric_gnn (este repo) | 145.923 | GNN equivariante | 0,3707 | 0,7934 | Exacta (O24 y SO3) | CC-BY-4.0 |
| e3nn_porenet (este repo) | 164.760 | e3nn equivariante | 0,3668 | 0,8053 | Exacta (O24 y SO3) | CC-BY-4.0 |
| kozeny_carman_fit_isotropic (este repo) | 0 | Ajuste analítico isotrópico | 0,4857 | 0,6638 | Exacta por construcción | CC-BY-4.0 |

No se dispone en la información proporcionada de otros modelos comparables publicados para predicción del tensor de permeabilidad de roca digital (no disponible).

## Limitaciones y advertencias

- Los resultados proceden exclusivamente de datos sintéticos (GRF con covarianza gaussiana); la propia card advierte que "no son rendimiento de campo ni de laboratorio".
- La etiqueta de entrenamiento es una aproximación proxy a la permeabilidad de Stokes (homogeneización darciana con conductividad de Poiseuille local y discreción FV de 7 puntos), no un solver LBM ni Navier-Stokes completo; el sesgo del simulador se traslada al modelo.
- Dominio restringido: volúmenes 64^3, porosidad 0,17–0,36, longitudes de correlación 0,045–0,08 y anisotropías dentro de U(-0,35, 0,8); fuera de ese rango no hay garantía de validez.
- No se validó en datos reales ni en OOD: el test con DeePore no se pudo ejecutar por un fallo al cargar los datos.
- Riesgo de error relativo en el tensor del ~30% en `cnn3d` y `e3nn_surface`, y ~37% en `e3nn_porenet` y `fabric_gnn`; para uso cuantitativo en producción conviene verificación posterior con el solver.
- La CNN3D no es equivariante y debe evitarse si la roca se va a analizar en marcos de referencia girados.
- Sin información sobre idiolecto, idioma, sesgo demográfico ni contenido sensible (no aplican): no hay entradas de texto ni salida lingüística.
- Licencia CC-BY-4.0: permite uso comercial con atribución; hay que citar al autor. El propio autor no indica restricciones adicionales.
- El repositorio pesa 0,0 GB y no viene con pipeline en Hugging Face (`pipeline: no disponible`); es necesario descargar safetensors, config.json y el `train.py` del repositorio.
- No se reportan cuantizaciones; en práctica solo se puede cargar en la precisión de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asymmetricOps/ksa-gdl-equivariant-permeability
- Script de entrenamiento y generación de datos: https://huggingface.co/asymmetricOps/ksa-gdl-equivariant-permeability/blob/main/train.py
- Repositorio e3nn (referencia de la capa equivariante): https://github.com/e3nn/e3nn
- Datos DeePore (no probados en este modelo): no disponible como enlace en la información proporcionada
- Paper, blog o demo adicionales: no disponible
- `results.json` con `equiv_err_O24_reextracted`: dentro del repositorio de Hugging Face (no se informa de una URL directa)
