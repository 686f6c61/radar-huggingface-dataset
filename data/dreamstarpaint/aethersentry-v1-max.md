# DreamStarPaint/AetherSentry-V1-Max

## Resumen

AetherSentry V1 Max es un modelo de deteccion de anomalias en trafico de red desarrollado por DreamStarPaint, disenado especificamente para intrusion detection sin necesidad de etiquetas de ataque. A diferencia de los enfoques supervisados clasicos, el modelo se entrena unicamente con ventanas de trafico normal y detecta intrusiones midiendo la desviacion respecto a la variedad normal aprendida. La arquitectura, denominada OFSS (Oscillator Field State Space), sustituye el clasico apilamiento de capas transformer por la resolucion numerica de una ecuacion diferencial ordinaria sobre un campo de osciladores complejos.

El modelo destaca por su extremadamente baja huella de parametros (44.330 en la configuracion CIC y 60.500 en la NSL) y por su enfoque fisico: el estado latente es un campo de osciladores complejos Psi en C^{64x128} que evoluciona durante K=8 pasos de integracion IMEX con pesos compartidos. La dependencia de largo alcance se modela mediante convolucion FFT con nucleo de memoria y acoplamiento global de Kuramoto, prescindiendo por completo de mecanismos de atencion. El modelo se publica bajo licencia CC-BY-4.0 y esta orientado a despliegues de ciberseguridad en tiempo real con requisitos de recursos muy modestos.

La relevancia actual del modelo radica en su propuesta de arquitectura alternativa (inspirada en sistemas fisicos y en el marco PMNN v0.1) para un problema de produccion concreto como es la deteccion de intrusiones en red, donde los enfoques supervisados sufren por la escasez de muestras etiquetadas de ataques novedosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OFSS (Oscillator Field State Space): campo de osciladores complejos con integracion IMEX, sin capas ni atencion |
| Parametros totales | 44.330 (configuracion CIC-IDS2017) / 60.500 (configuracion NSL-KDD) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de trafico de 64 x 80 (64 pasos de flujo, 80 caracteristicas: 77 numericas + 3 de comportamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico sobre trafico de red, no linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (repo de 0.0 GB, sin pesos publicados) |

## Arquitectura y entrenamiento

El modelo implementa el marco OFSS (S, L, K, G, R) descrito en la documentacion del autor. El estado S es un campo de osciladores complejos Psi en C^{64x128}, compilado a partir de la ventana de trafico mediante un FieldCompiler con amplitud acotada A_max*sigmoid y proyeccion de fase. El operador estructural L combina cuatro componentes: L_diag (avance exponencial exacto con disipacion), L_block (mezcla entre canales con parametrizacion -A-dagger*A + i(B-B-dagger)), L_circ (convolucion circular FFT en el eje temporal) y L_lowrank (acoplamiento global de campo medio). La parte de acoplamiento K incluye dos mecanismos de Kuramoto (media de campo en canales y Toeplitz estructurado en secuencia con distancia maxima 16), un nucleo de memoria implementado como convolucion FFT en frecuencia, y cuatro terminos no lineales: ResonanceGate, StandingWaveLock, FieldDriftGuidance y GlobalDirection. La lectura R produce x_hat = 2*Re(Psi) y la puntuacion de anomalia se calcula como norma del campo de deriva V = (a_P - x) + lambda*(x_hat - x).

El entrenamiento es puramente no supervisado y se realiza solo sobre ventanas de trafico normal. La funcion de perdida combina cinco terminos: L_drift (reconstruccion mas termino de variedad y penalizacion anti-colapso), L_energy (energia del campo acotada), L_sync (fomento de sincronizacion de fase en trafico normal), L_sw (varianza de diferencias de fase adyacentes, correspondiente a onda estacionaria) y L_F (energia interna XY). El modelo emplea un curriculum kappa(t) que va de regimen caotico a sincronizado, una temperatura T(t) con enfriamiento coseno y ruido de fluctuacion-disipacion inyectado durante el entrenamiento. La documentacion menciona explicitamente que el termino de entropia de la energia libre se mantiene como salida interpretable pero no se incluye en la perdida, ya que un experimento A/B mostro que activarlo degradaba el AUROC en NSL-KDD de 0,9141 a 0,8921.

## Capacidades

- Deteccion no supervisada de anomalias en trafico de red: solo requiere ventanas de trafico normal para el entrenamiento.
- Puntuacion de anomalia con descomposicion interpretable: energia del campo, parametro de orden de sincronizacion r, norma del campo y descomposicion termodinamica (energia interna U, entropia S, energia libre F).
- Procesamiento de ventanas de 64 pasos con 80 caracteristicas (77 numericas y 3 de comportamiento).
- Inferencia en un unico forward pass (1-NFE) con K=8 pasos de integracion de pesos compartidos.
- Modelado de dependencias de largo alcance mediante convolucion FFT y acoplamiento de Kuramoto, sin matrices de atencion.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, vision, tool calling ni capacidades de agente.
- No es un modelo multilingue ni linguistico: opera sobre tensores numericos de flujo de red.

## Casos de uso

- Deteccion de intrusiones en red en produccion: el modelo puntua ventanas de trafico en tiempo real y senala desviaciones respecto a la variedad normal aprendida, sin necesidad de etiquetas de ataque, lo que permite desplegarlo en entornos donde las firmas no cubren ataques novedosos.
- Monitorizacion de red corporativa con requisitos minimos de hardware: con 44.330-60.500 parametros y un pico de memoria de 0,125-0,878 GB, puede ejecutarse en el borde (edge) o en servidores modestos junto a los colectores de flujo.
- Analisis forense y triaje de alertas: la descomposicion en energia, sincronizacion y energia libre permite a un analista inspeccionar por que una ventana se ha marcado como anomala, no solo el score final.
- Filtrado previo en pipelines SOC: puede actuar como primera etapa de triaje que descarta trafico claramente normal antes de pasar a clasificadores supervisados mas costosos.
- Deteccion de exfiltracion y beaconing: la sensibilidad a cambios en la sincronizacion de fase y en la norma del campo de deriva lo hace adecuado para detectar patrones periodicos sutiles que no coinciden con firmas conocidas.
- Validacion en entornos OT/IoT con trafico muy estable: al entrenarse solo con trafico normal, se adapta a lineas base especificas de redes industriales donde las desviaciones son raras pero criticas.
- Investigacion en arquitecturas fisicas alternativas: sirve como referencia reproducible para estudiar el marco OFSS y PMNN frente a transformers en tareas de deteccion tabular/secuencial.

## Benchmarks y rendimiento

La model card menciona un resultado concreto: en NSL-KDD, el AUROC pasa de 0,9141 a 0,8921 cuando se activa el termino de entropia en la perdida (experimento A/B). No se han publicado en la informacion disponible resultados completos de benchmarks (matriz de confusion, precision/recall, F1, comparacion con detectores clasicos) para CIC-IDS2017 ni para NSL-KDD.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 0,125-0,878 GB segun la configuracion y el lote, segun la model card.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; el autor indica que 4 GB de VRAM bastan para entrenamiento.
- Cabe en GPU consumer: si, incluidas GTX 1050 Ti, RTX 3050, RTX 4060 y superiores.
- Tambien es viable en CPU para inferencia en tiempo real dado el reducido numero de parametros.
- Opciones de despliegue: no se especifican en la informacion disponible; al ser un modelo PyTorch de ~44-60 mil parametros, es desplegable con PyTorch nativo o exportacion a ONNX. No hay pesos publicados en el repositorio (tamano 0.0 GB), por lo que actualmente no es desplegable sin acceso al codigo del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| AetherSentry V1 Max | 44.330-60.500 | Ventana 64x80 | OFSS fisico no supervisado | CC-BY-4.0 | Repo vacio (0.0 GB) |
| AetherSentry Flash / Pro | No disponible | No disponible | MLP + MoE, mismo marco | No disponible | No disponible |
| Autoencoders clasicos para IDS (p. ej. Kitsune) | ~10^4-10^5 | Variable | Autoencoder ensemble | Variable | Publicos en repos academicos |
| Isolation Forest / One-Class SVM | No aplica | No aplica | Estadistico | Variable | Implementaciones estandar |

La comparativa directa con modelos de la misma categoria (detectores no supervisados de intrusion) no esta disponible en la informacion proporcionada. Frente a los detectores clasicos, AetherSentry V1 Max se distingue por la descomposicion fisica interpretable y por su arquitectura sin atencion, pero no hay datos publicados que permitan comparar metricas de deteccion de forma rigurosa.

## Limitaciones y advertencias

- El repositorio de Hugging Face ocupa 0.0 GB: no hay pesos publicados, por lo que el modelo no es actualmente desplegable sin acceso al codigo del autor.
- La model card esta redactada principalmente en chino; parte de la documentacion tecnica (referencias a PMNN v0.1 y al white paper OFSS) no esta disponible en castellano ni en ingles.
- El modelo no es linguistico ni generativo: no debe evaluarse con benchmarks de LLM ni usarse para tareas de texto, codigo o razonamiento.
- El entrenamiento es puramente no supervisado sobre trafico normal: el rendimiento depende criticamente de que la linea base de trafico normal sea representativa; trafico legitimo raro o cambios de red pueden generar falsos positivos.
- El autor documenta que el termino de entropia en la perdida degrada el AUROC en NSL-KDD (de 0,9141 a 0,8921), lo que indica sensibilidad de la configuracion a hiperparametros de la funcion de perdida.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no se especifican restricciones adicionales de responsabilidad ni garantias.
- No se han publicado resultados de benchmarks completos (precision, recall, F1, latencia) ni validacion en escenarios de produccion.
- La dependencia de caracteristicas tabulares concretas (77 numericas + 3 de comportamiento) implica que el modelo no procesa paquetes crudos sin un pipeline de extraccion de caracteristicas previo.
- Las etiquetas de razonamiento no aparecen en la documentacion; no hay modo de pensamiento ni capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherSentry-V1-Max
- Dataset NSL-KDD (version del autor): https://huggingface.co/datasets/DreamStarPaint/NSL-KDD
- Dataset CIC-IDS2017 (version del autor): https://huggingface.co/datasets/DreamStarPaint/CIC-IDS2017
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
