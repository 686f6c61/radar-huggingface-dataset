# aag1091/netconfig-slm-qwen3-4b

## Resumen

NetConfig SLM · Qwen3-4B es un ajuste fino (fine-tune) completo de Qwen/Qwen3-4B-Base, desarrollado por Avinash Gosavi (usuario aag1091) dentro del proyecto NetConfig. Su objetivo es generar borradores de comandos de configuración de Cisco IOS XE a partir de peticiones en inglés, cubriendo conmutación, trunks y SVIs, enrutamiento estático, OSPF de área única, eBGP básico y gestión de interfaces.

El modelo entrena los 4.022.468.096 parámetros del modelo base sobre 4.496 ejemplos del dataset aag1091/netconfig-slm-dataset. Se publica con pesos en safetensors y una cuantización GGUF (q4_k_m) pensada para inferencia local con llama-cpp-python, y se distribuye bajo licencia Apache-2.0. Su relevancia radica en que aborda una tarea de dominio muy acotada (automatización de red) con un modelo pequeño que cabe en hardware de consumo, y acompaña la publicación con una evaluación reproducible sobre 252 peticiones retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Base; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo local usa n_ctx=1536 |
| Tipos de cuantizacion | GGUF q4_k_m (publicada); otros formatos no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna más allá de que deriva de Qwen/Qwen3-4B-Base, un transformer de 4,02 mil millones de parámetros. El ajuste fino cubre todos los parámetros del modelo base, es decir, es un fine-tune completo y no un adaptador LoRA. No se especifica si se aplicaron técnicas de RLHF, DPO u otras fases de alineación; la model card no menciona ninguna.

El entrenamiento se realizó sobre 4.496 ejemplos del dataset aag1091/netconfig-slm-dataset, orientados a generación de configuración de red Cisco IOS XE. El número de tokens de entrenamiento, la composición detallada del dataset y la duración del entrenamiento no están disponibles. La evaluación se hizo con decodificación greedy sobre 252 peticiones retenidas, lo que indica un enfoque de evaluación determinista y reproducible.

## Capacidades

- Generación de comandos de configuración de Cisco IOS XE a partir de instrucciones en inglés.
- Cobertura de dominios concretos: conmutación (VLAN), trunks y SVIs, enrutamiento estático, OSPF de área única, eBGP básico y gestión de interfaces.
- Generación de texto conversacional con formato de chat (etiquetas `im_start`/`im_end` en el ejemplo).
- Parada limpia de generación (clean stop) en el 94,8 % de los casos evaluados.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking).
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Borrador de configuración de VLAN: el modelo genera comandos como la creación de una VLAN con nombre a partir de una petición en inglés, útil como primer paso en un flujo de aprovisionamiento de switches.
- Provisión de trunks y SVIs: traduce descripciones de enlaces troncales y interfaces virtuales a sintaxis IOS XE, reduciendo el tiempo de escritura manual en entornos de laboratorio o staging.
- Configuración de enrutamiento estático: genera rutas estáticas a partir de requisitos de red expresados en lenguaje natural, como apoyo a scripts de automatización.
- Despliegue de OSPF de área única: produce la configuración base de OSPF para routers, revisable antes de aplicarla en producción.
- Configuración de eBGP básico: genera los bloques iniciales de vecinos y anuncios eBGP para escenarios de interconexión sencillos.
- Gestión de interfaces: crea o modifica configuraciones de interfaz (descripción, estado, direccionamiento) a partir de instrucciones textuales.
- Evaluación y formación: al ser un modelo pequeño con GGUF q4_k_m, sirve para probar pipelines de automatización de red en local con llama-cpp-python sin depender de la nube.

## Benchmarks y rendimiento

Evaluación v0 sobre 252 peticiones retenidas con decodificación greedy:

| Comprobacion | Aprobadas | Tasa |
|---|---:|---:|
| Análisis sintáctico de CLI (CLI parsing) | 252/252 | 100 % |
| Simulación con Batfish | 249/252 | 98,8 % |
| Coincidencia de intención, automática | 219/252 | 86,9 % |
| Coincidencia de intención, tras revisión | 233/252 | 92,5 % |
| Parada limpia (clean stop) | 239/252 | 94,8 % |

La model card indica que un reanálisis independiente identificó 14 errores del verificador automático; la puntuación revisada usa las mismas salidas. Estos resultados cubren solo simulación. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) ni una puntuación separada para la versión cuantizada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 4,02 B de parámetros, en fp16 rondaría unos 8 GB de pesos; la versión GGUF q4_k_m reduce el peso a aproximadamente 2,5-3 GB, aunque la model card no confirma cifras exactas.
- GPU recomendadas: no especificadas. Por tamaño, el modelo en cuantización q4_k_m es apto para GPU de consumo; en fp16 requeriría GPU con al menos 8-10 GB de VRAM.
- Cabe en GPU de consumo: sí, en cuantización q4_k_m (el ejemplo oficial usa llama-cpp-python en local).
- Opciones de despliegue: llama-cpp-python con GGUF (documentado); vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aag1091/netconfig-slm-qwen3-4b | 4,02 B | no disponible | Configuración de red Cisco IOS XE | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3-4B-Base | 4,02 B | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en automatización de red | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo con datos en la información proporcionada es el modelo base Qwen3-4B-Base, del que este fine-tune hereda arquitectura y tamaño. No se dispone de datos de rendimiento del modelo base en esta tarea para comparar tasas.

## Limitaciones y advertencias

- Las listas de puertos largas pueden truncarse y los hostnames pueden ser incorrectos, según la propia model card.
- Los resultados de evaluación cubren solo simulación; se recomienda revisar cada borrador offline antes de aplicar cualquier cambio en producción.
- Riesgo de alucinación en comandos de configuración: el modelo puede generar sintaxis válida pero semánticamente incorrecta (la coincidencia de intención tras revisión es del 92,5 %, no del 100 %).
- El alcance de dominio es limitado: solo cubre los temas entrenados (VLAN, trunks, SVIs, routing estático, OSPF área única, eBGP básico, interfaces); fuera de ese ámbito el comportamiento no está garantizado.
- Idioma limitado al inglés.
- No se documentan sesgos específicos ni restricciones adicionales de licencia; Apache-2.0 permite uso comercial, pero el modelo base y el fine-tune exigen cumplir los términos de Apache-2.0.
- La versión cuantizada no tiene una evaluación separada publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b
- Dataset: https://huggingface.co/datasets/aag1091/netconfig-slm-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Proyecto NetConfig: https://www.avinashgosavi.com/netconfig/
- Autor: https://www.avinashgosavi.com/about/
- Estudio de incidentes de cuatro modelos: https://www.avinashgosavi.com/post/netconfig-recovery-verification/
- Repositorio de resultados de agentes: https://github.com/aag1091-alt/netconfig-openenv/issues/1
- Informe completo de entrenamiento y evaluación v0: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b/blob/4dd77f44f3d4f392c72b3647275a0991b22065a9/README.md
- Resultados y método de Stateful Bench: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/REPORT.md
- Tabla CSV de puntuaciones: https://github.com/aag1091-alt/netconfig-stateful-bench/blob/main/results/inkling-648/comparison.csv
