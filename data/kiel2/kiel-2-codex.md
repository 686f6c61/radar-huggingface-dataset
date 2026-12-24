# kiel2/kiel-2-codex

## Resumen

kiel-2-codex es un modelo de lenguaje y vision multimodal especializado en generacion de codigo, publicado por el usuario kiel2 en Hugging Face. Se trata de un ajuste fino (fine-tuning) mediante LoRA sobre Qwen/Qwen3-VL-4B-Instruct, un modelo vision-language de 4.000 millones de parametros de la familia Qwen3 de Alibaba. El modelo combina percepcion visual con generacion de codigo, traduccion de disenos a codigo (layout translation) y seguimiento de instrucciones tecnicas.

El repositorio incluye tres artefactos: pesos cuantizados a 4 bits en el subdirectorio `4bit/`, pesos completos en 16 bits en `16bit/` y los adaptadores LoRA originales en la raiz (`adapter_model.safetensors`), junto con el tokenizer y la plantilla de chat. El tamano total del repositorio es de 34,3 GB.

Es relevante para desarrolladores que necesitan un modelo pequeno (4B) capaz de procesar capturas de pantalla, diagramas o interfaces y generar codigo a partir de ellas, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. El modelo se actualizo por ultima vez el 21 de diciembre de 2026 y acumula 86 descargas y 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3-VL-4B-Instruct) con adaptador LoRA |
| Parametros totales | ~4.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits y 16 bits (bfloat16/float16) |
| Idiomas soportados | Ingles (segun metadatos de Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA + pesos cuantizados y completos) |

## Arquitectura y entrenamiento

kiel-2-codex parte de Qwen/Qwen3-VL-4B-Instruct, un modelo multimodal de vision y lenguaje de ~4B parametros. Sobre esa base se aplico un ajuste fino con LoRA utilizando el framework Unsloth junto con Hugging Face TRL y PEFT. El objetivo declarado del ajuste es la generacion multimodal de codigo y el analisis de estructura de layouts (por ejemplo, convertir capturas de interfaz o diagramas en codigo o describir su organizacion).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco describe innovaciones tecnicas especificas mas alla del uso de LoRA sobre el modelo base. El repositorio separa los pesos en dos formatos (4 bits y 16 bits) para facilitar el despliegue en distintos presupuestos de VRAM, y conserva los adaptadores LoRA sin fusionar en la raiz del repositorio.

## Capacidades

- Generacion de codigo a partir de entradas visuales (capturas de pantalla, diagramas, interfaces).
- Comprension de imagenes y analisis de estructura de layouts (layout translation).
- Seguimiento de instrucciones tecnicas y generacion de texto conversacional.
- Capacidad multimodal heredada del modelo base Qwen3-VL-4B-Instruct (vision y texto).
- Generacion de texto estandar mediante el pipeline `text-generation`.
- Inferencia en dos precisiones: 4 bits (entornos con poca VRAM) y 16 bits (mayor fidelidad).
- Compatible con `transformers` mediante `AutoModelForVision2Seq` y `AutoProcessor`.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: unicamente ingles segun los metadatos del repositorio.

## Casos de uso

- Traduccion de disenos a codigo: a partir de una captura de interfaz o mockup, el modelo puede generar HTML, CSS o componentes de frontend. Su ajuste especifico en layout translation lo hace adecuado para este flujo.
- Extraccion de codigo desde imagenes: capturas de fragmentos de codigo en documentacion, presentaciones o videos pueden convertirse a texto editable, aprovechando su capacidad vision-language.
- Asistencia en documentacion tecnica: describir diagramas de arquitectura o diagramas de flujo y generar explicaciones o pseudocodigo asociado.
- Prototipado rapido en entornos con VRAM limitada: la variante 4 bits permite desplegar el modelo en GPUs consumer o en una Tesla T4, lo que facilita prototipar herramientas de generacion de codigo asistida por vision sin infraestructura dedicada.
- Automatizacion de tareas de QA visual sobre interfaces: el modelo puede analizar capturas de una aplicacion y generar scripts de prueba o descripciones estructurales de la pantalla capturada.
- Generacion de codigo en pipelines locales de desarrollo: al ser un modelo de 4B con licencia Apache 2.0, puede integrarse en entornos de desarrollo internos sin coste de licencia ni envio de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante 16 bits requiere aproximadamente 8-10 GB de VRAM para inferencia (4B parametros mas overhead de activaciones y vision encoder); la variante 4 bits puede operar en torno a 4-6 GB.
- GPU recomendadas: Tesla T4 (mencionada explicitamente por el autor para la variante 4 bits), GPUs consumer con 8-12 GB o mas (RTX 3060, 4070, 4090), y GPUs de datacenter (A100, H100) para la variante 16 bits con mayor margen.
- Cabe en GPU consumer: la variante 4 bits esta pensada para GPUs consumer; la variante 16 bits encaja en GPUs con 10 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForVision2Seq` y `AutoProcessor` desde los subdirectorios `4bit/` o `16bit/`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kiel-2-codex | ~4B | No disponible | Apache 2.0 | Hugging Face (kiel2/kiel-2-codex) | Fine-tune LoRA de Qwen3-VL-4B-Instruct |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | No disponible | Apache 2.0 | Hugging Face | Modelo base; mismo presupuesto de VRAM |
| Otros modelos codex/de codigo de ~4B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar el modelo base Qwen3-VL-4B y entrenarse presumiblemente con datos de codigo y layouts, puede presentar sesgos propios de esos dominios.
- Riesgo de alucinacion: inherente a los modelos generativos de 4B, especialmente al interpretar imagenes ambiguas o diagramas incompletos.
- Limitaciones de idioma: los metadatos indican solo ingles; el soporte real de espanol u otros idiomas no esta verificado.
- Longitud de contexto: no documentada en la model card; no debe asumirse la del modelo base sin verificacion.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales conocidas para uso comercial; conviene revisar la licencia del modelo base por si cambia.
- Caveats de produccion: el modelo tiene un unico like y 86 descargas, con ultima actualizacion reciente (diciembre de 2026) y un autor de perfil poco conocido; no se documentan evaluaciones cuantitativas ni pruebas de robustez. El ejemplo de codigo de la model card referencia el ID `kieltech-models/kiel-2-codex`, distinto del ID real del repositorio (`kiel2/kiel-2-codex`), lo que puede dificultar la carga directa.
- El repositorio mezcla adaptadores LoRA y pesos completos en subdirectorios; es necesario especificar `subfolder` correctamente al cargar o fusionar los adaptadores antes del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-2-codex
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Framework de ajuste: https://github.com/unslothai/unsloth
- TRL: https://huggingface.co/docs/trl
- PEFT: https://huggingface.co/docs/peft
