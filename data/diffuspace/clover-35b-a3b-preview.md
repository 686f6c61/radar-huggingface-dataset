# Diffuspace/Clover-35B-A3B-Preview

## Resumen
Clover-35B-A3B-Preview es el primer modelo publicado por DiffuSpace y se presenta como un modelo de lenguaje de difusion (diffusion language model) de codigo abierto con un backbone de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. Deriva de Qwen3.6-35B-A3B, del que conserva la arquitectura hibrida Gated DeltaNet (GDN) y atencion completa, con 40 capas, 256 expertos enrutados, enrutamiento top-8 y un experto compartido por capa.

Su rasgo diferencial es la generacion por difusion en bloques: en lugar de decodificar token a token de forma autorregresiva, parte de bloques con tokens enmascarados y resuelve en paralelo las posiciones de mayor confianza mediante decodificacion LowConfidence, con valores por defecto de `block_size=32` y `threshold=0.95`. Ademas incorpora atencion bidireccional dentro del bloque ruidoso manteniendo el prefijo causal, y una ventana de contexto de 128K tokens (131.072).

Es relevante porque combina un backbone MoE de ultima generacion con un paradigma de decodificacion no autorregresivo y soporte de decodificacion autoespeculativa en backends como SGLang y llama.cpp, lo que lo sitúa como una alternativa experimental de alto rendimiento dentro de los modelos de difusion open source, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet (GDN) / atencion completa con mezcla de expertos (MoE) y difusion en bloques |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 128K (131.072 tokens, prompt y respuesta juntos) |
| Tipos de cuantizacion | No disponible (la model card solo menciona pesos en BF16; la implementacion oficial en llama.cpp sugiere soporte de cuantizacion, pero no se detalla) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 69,3 GB, pesos BF16) |

## Arquitectura y entrenamiento
Clover es un modelo solo de texto derivado de Qwen3.6-35B-A3B. Retiene el backbone MoE hibrido con Gated DeltaNet y atencion completa: 40 capas, 256 expertos enrutados, enrutamiento top-8 por token y un experto compartido por capa. Sobre esa base se anaden parametros GDN aprendidos para atencion bidireccional en bloque, incluidos pesos de convolucion por la derecha y controles softmax, que permiten a los tokens atender dentro del bloque ruidoso conservando el prefijo causal.

El mecanismo de generacion es difusion en bloques con decodificacion LowConfidence: cada bloque arranca con tokens enmascarados y se resuelven en paralelo las posiciones cuya confianza supera el umbral (`threshold=0.95`); si ninguna lo supera, se rellena la posicion mas confiable para garantizar progreso. Al resolverse, el bloque pasa a formar parte del prefijo del siguiente. La implementacion oficial incluye decodificacion autoespeculativa en SGLang y llama.cpp. Durante el denoising por bloques se puede restringir el enrutamiento a un subconjunto compartido de expertos (`moe_block_coreset_enabled=true`, `moe_block_coreset_top_p=0.9`), lo que reduce el numero de expertos distintos usados por bloque.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`) con plantilla de chat y modo de pensamiento activable (`enable_thinking=True`).
- Razonamiento en modo thinking, con controles especificos para cerrar la fase de pensamiento (`dllm_think_end_bias`).
- Evaluaciones de tipo agente: la model card publica resultados en benchmarks agenticos (enlazados en el blog de lanzamiento).
- Contexto largo de 128K tokens para prompt y respuesta combinados.
- Generacion por difusion en bloques con resolucion paralela de tokens de alta confianza.
- Decodificacion autoespeculativa mediante implementaciones oficiales en SGLang y llama.cpp.
- Controles de generacion integrados contra repeticiones en salidas largas (penalizacion de presencia 0.9, penalizacion de repeticion 1.05, penalizacion de longitud y sesgo de fin de thinking).
- Seleccion de expertos a nivel de bloque durante el denoising para reducir el conjunto de expertos activos.
- Modelo solo de texto: no se indica soporte de vision ni audio.
- No se indica de forma explicita soporte de tool calling o function calling en la informacion disponible.

## Casos de uso
- Generacion de texto conversacional de contexto largo: el modelo admite hasta 131.072 tokens entre prompt y respuesta, lo que permite mantener conversaciones multi-turno o resumir documentos extensos sin truncar el historial.
- Razonamiento con modo thinking: la plantilla de chat con `enable_thinking=True` y los controles de cierre de fase de pensamiento permiten usarlo en tareas de razonamiento complejo donde interesa separar el borrador interno de la respuesta final.
- Flujos agenticos: la model card reporta resultados en benchmarks agenticos, por lo que es candidato para pipelines de agentes multi-paso, siempre que se valide el soporte real de tool calling en la implementacion elegida.
- Investigacion en modelos de difusion: al ser un modelo de difusion open source con backbone MoE, sirve como banco de pruebas para estudiar decodificacion LowConfidence, atencion bidireccional en bloque y politicas de seleccion de expertos.
- Evaluacion de decodificacion autoespeculativa: las implementaciones oficiales en SGLang y llama.cpp permiten medir aceleraciones frente a la decodificacion en bloques estandar en entornos de investigacion.
- Generacion de respuestas largas controladas: los controles de penalizacion de longitud y de fin de thinking, activados por defecto, estan pensados para evitar repeticiones en salidas muy largas, utiles en tareas de redaccion extensa.
- Despliegue experimental en produccion con llama.cpp o SGLang: al contar con codigo e implementaciones de inferencia publicados, puede integrarse en entornos que ya usen esos backends, con la cautela de que es una version Preview.

## Benchmarks y rendimiento
La model card afirma un rendimiento de ultima generacion entre los modelos de difusion open source en los benchmarks publicados en su blog de lanzamiento, pero los resultados numericos no estan incluidos en la informacion proporcionada (se enlazan como imagenes y secciones del blog).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 69 GB para los pesos, mas el estado de inferencia (la propia model card indica usar una GPU con memoria suficiente para los pesos BF16 de unos 69 GB).
- GPU recomendadas: no se especifican; por el volumen de pesos en BF16 encaja en GPU de centro de datos con 80 GB o mas (por ejemplo A100 80GB o H100), y en configuraciones multi-GPU mediante `device_map`.
- GPU de consumo: no es viable en BF16 en GPUs de consumo; la model card no detalla opciones cuantizadas, aunque la existencia de implementacion en llama.cpp sugiere que podria ejecutarse con cuantizacion, sin datos confirmados de VRAM resultante.
- Opciones de despliegue: Transformers 5.19.0 con PyTorch 2.10 o superior y `trust_remote_code=True`; implementaciones oficiales en SGLang y llama.cpp con decodificacion autoespeculativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia |
|---|---|---|---|---|
| Clover-35B-A3B-Preview | 35B totales / ~3B activos (MoE) | 128K | Difusion en bloques + MoE | Apache 2.0 |
| Qwen3.6-35B-A3B (modelo base) | 35B totales / ~3B activos (MoE) | No disponible en la informacion proporcionada | Autorregresivo | No disponible en la informacion proporcionada |
| Otros modelos de difusion open source | No disponible | No disponible | Difusion | No disponible |

La comparativa con el modelo base es directa porque Clover deriva de Qwen3.6-35B-A3B y conserva su backbone MoE hibrido GDN / atencion completa; la diferencia principal es el paradigma de generacion (difusion en bloques con atencion bidireccional y decodificacion LowConfidence frente a generacion autorregresiva). No se dispone de datos numericos de benchmarks ni de especificaciones de terceros modelos de difusion en la informacion proporcionada.

## Limitaciones y advertencias
- Es una version Preview: el autor no garantiza estabilidad de la API ni del comportamiento en produccion.
- Riesgo de repeticion en generaciones muy largas: la propia model card reconoce que las salidas largas pueden volverse repetitivas y requiere controles especificos activados por defecto (`presence_penalty=0.9`, `repetition_penalty=1.05`, `dllm_length_penalty=10.0`).
- Requiere codigo personalizado: hay que usar `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio del modelo.
- Dependencias de version estrictas: Transformers 5.19.0 y PyTorch 2.10 o superior segun la model card.
- Contexto limitado a 128K: las peticiones que excedan el limite se rechazan, incluido el espacio necesario para resolver el ultimo bloque completo.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan evaluaciones de fiabilidad; al ser un modelo de difusion, la generacion paralela por bloques puede introducir artefactos propios del paradigma.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.6-35B-A3B, cuya licencia no se detalla en la informacion disponible.
- No se indica soporte explicito de tool calling, vision ni audio, por lo que no deben asumirse en produccion sin validacion.

## Enlaces
- Hugging Face: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.24636
- Blog de lanzamiento: https://diffuspace.ai/blog/clover-35b/
- Repositorio de codigo e implementaciones de inferencia: https://github.com/DiffuSpace/Clover-35B-A3B-Preview
- Sitio de DiffuSpace: https://diffuspace.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
