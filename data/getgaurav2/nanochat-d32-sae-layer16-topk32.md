# getgaurav2/nanochat-d32-sae-layer16-topk32

## Resumen

nanochat-d32-sae-layer16-topk32 es un autoencoder disperso (SAE, sparse autoencoder) entrenado sobre las activaciones internas del modelo karpathy/nanochat-d32, un transformer de 1.88B parametros. No es un modelo generativo: es una herramienta de interpretabilidad mecanistica cuyo objetivo es descomponer las activaciones residuales de la capa 16 en caracteristicas monosenmanticas y dispersas, facilitando el analisis de que representa internamente el modelo base.

El SAE emplea una arquitectura TopK con k=32, expandiendo las 2048 dimensiones residuales del modelo base a un diccionario de 8192 caracteristicas latentes. Se entreno durante 3 epocas sobre 50.000 activaciones extraidas de WikiText-103, alcanzando una perdida de entrenamiento de 0.446934 y una varianza explicada del 57,3%. De las 8192 caracteristicas, 2176 (27%) permanecen activas tras el entrenamiento.

Su relevancia es acotada pero especifica: cubre un hueco practico para quien quiera hacer analisis de circuitos o feature steering sobre nanochat-d32 sin tener que entrenar un SAE desde cero. El repositorio ocupa 0,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso TopK (k=32) sobre activaciones residuales |
| Parametros totales | no disponible (dimensiones 2048 → 8192 → 2048) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (herramienta de interpretabilidad, no modelo generativo) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible (heredados del dataset WikiText-103, predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`.pt`, `sae_final.pt`) |
| Modelo base | karpathy/nanochat-d32 (1.88B parametros, bfloat16) |
| Capa objetivo | 16 (`blocks.16.hook_resid_post`) |
| Varianza explicada | 57,3% |
| Caracteristicas vivas | 2176 / 8192 (27%) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El SAE sigue la formulacion TopK: una proyeccion lineal de 2048 a 8192 dimensiones, una funcion de activacion que retiene solo las k=32 caracteristicas de mayor magnitud (en lugar de una penalizacion L1), y una proyeccion de vuelta a 2048 dimensiones para la reconstruccion. Esta variante evita el ajuste fino del coeficiente de esparsidad tipico de los SAE basados en L1 y proporciona un numero fijo de caracteristicas activas por token, lo que simplifica el analisis.

El entrenamiento se realizo sobre 50.000 activaciones recogidas de WikiText-103 en la salida residual posterior del bloque 16 del modelo nanochat-d32, durante 3 epocas. Las activaciones se normalizan con media y desviacion tipica almacenadas en el checkpoint (`act_mean`, `act_std`), paso imprescindible antes de la inferencia. El codigo de entrenamiento proviene del repositorio nanochat-SAE de SolshineCode. No se documentan en la model card el uso de RLHF, DPO ni otras tecnicas de alineamiento, ya que no aplican a este tipo de artefacto.

## Capacidades

- Descomposicion de activaciones residuales de la capa 16 de nanochat-d32 en 8192 caracteristicas latentes.
- Extraccion de caracteristicas dispersas con k=32 activas por token, util para analisis de monosenmanticidad.
- Reconstruccion de activaciones con una varianza explicada del 57,3%.
- Base para feature steering, ablacion de caracteristicas y analisis de circuitos sobre el modelo base.
- Integracion con el ecosistema nanochat-SAE mediante las clases `SAEConfig` y `TopKSAE`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente una herramienta de interpretabilidad.

## Casos de uso

- Analisis de caracteristicas en investigacion de interpretabilidad: cargar el SAE sobre activaciones de la capa 16 de nanochat-d32 para identificar que direcciones del espacio residual se activan ante categorias semanticas concretas (sintaxis, entidades, topicos).
- Feature steering controlado: modificar la magnitud de caracteristicas especificas antes de la reconstruccion para observar cambios en la salida del modelo base, con la ventaja de disponer de un diccionario fijo de 8192 caracteristicas y k=32 activas.
- Ablacion de caracteristicas para estudiar circuitos: desactivar caracteristicas concretas y medir el impacto en la perplexidad o en tareas downstream de nanochat-d32, aislando componentes responsables de comportamientos especificos.
- Auditoria de sesgos internos: examinar que caracteristicas se activan con mayor frecuencia en textos de dominios sensibles, aprovechando que el SAE se entreno sobre WikiText-103 y ofrece una vision del espacio latente del modelo base.
- Docencia y reproduccion de experimentos: al ser un artefacto pequeno (0,3 GB) y con codigo publico en nanochat-SAE, sirve para que investigadores noveles reproduzcan el flujo completo de entrenamiento e inspeccion de un SAE TopK.
- Comparacion de SAE sobre distintas capas o modelos: el mismo pipeline permite entrenar SAE analogos en otras capas de nanochat-d32 y contrastar la varianza explicada y el numero de caracteristicas vivas como metrica de calidad de la representacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento (mejor) | 0.446934 |
| Varianza explicada | 57,3% |
| Caracteristicas vivas | 2176 / 8192 (27%) |
| Epocas | 3 |
| Activaciones de entrenamiento | 50.000 (WikiText-103) |
| k (TopK) | 32 |

No se han publicado resultados de benchmarks comparativos con otros SAE en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. El checkpoint ocupa 0,3 GB y las dimensiones del SAE (2048 → 8192 → 2048) implican aproximadamente 33,5 millones de parametros por matriz, manejables en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; tambien funciona en CPU para cargas por lotes pequenas.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: carga directa con PyTorch segun el snippet de la model card (`torch.load` + `TopKSAE`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles. Dependen del modelo base nanochat-d32, que debe ejecutarse en paralelo para extraer las activaciones de la capa 16.

## Comparativa con modelos similares

| Modelo | Base | Capa | Arquitectura | Caracteristicas | Varianza explicada | Licencia |
|---|---|---|---|---|---|---|
| nanochat-d32-sae-layer16-topk32 | nanochat-d32 (1.88B) | 16 | TopK (k=32) | 8192 (2176 vivas) | 57,3% | MIT |
| SAE de GPT-2 small (referencia OpenAI) | GPT-2 small | residual | TopK / L1 | variable | no disponible | MIT |
| SAE de Gemma Scope | Gemma 2 | multiples | JumpReLU | variable | no disponible | Gemma Terms |
| SAE de Llama Scope | Llama 3.1 8B | multiples | JumpReLU | variable | no disponible | Llama 3.1 |

No se dispone de datos publicados que permitan una comparacion cuantitativa directa con estos SAE de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre la capa 16 del modelo nanochat-d32; no es transferible a otras capas ni a otros modelos sin reentrenamiento.
- La varianza explicada del 57,3% es moderada: una parte significativa de la informacion de las activaciones no se reconstruye, lo que limita la fidelidad del analisis.
- Solo el 27% de las caracteristicas (2176 de 8192) permanecen vivas, lo que reduce la cobertura efectiva del diccionario y sugiere que el entrenamiento podria beneficiarse de mas datos o ajustes de hiperparametros.
- El entrenamiento se realizo sobre solo 50.000 activaciones de WikiText-103, un corpus predominantemente en ingles; el SAE puede representar deficientemente dominios o idiomas no cubiertos.
- No es un modelo generativo: no debe usarse para producir texto, codigo ni respuestas, y no soporta tool calling ni agentes.
- Riesgo de interpretacion erronea de caracteristicas: la monosenmanticidad no esta garantizada y las etiquetas asignadas manualmente a caracteristicas pueden no reflejar su funcion real.
- Uso comercial permitido por la licencia MIT, pero la utilidad practica esta limitada a investigacion en interpretabilidad sobre el modelo base.
- La fecha de creacion del repositorio (2026) y la ausencia de descargas y likes indican que el artefacto no ha sido validado por la comunidad; conviene verificar la reproducibilidad antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/getgaurav2/nanochat-d32-sae-layer16-topk32
- Modelo base: https://huggingface.co/karpathy/nanochat-d32
- Repositorio de entrenamiento nanochat-SAE: https://github.com/SolshineCode/nanochat-SAE
