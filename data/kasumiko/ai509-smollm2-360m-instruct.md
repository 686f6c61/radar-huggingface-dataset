# Kasumiko/AI509-SmolLM2-360M-Instruct

## Resumen

AI509-SmolLM2-360M-Instruct es un adaptador LoRA (PEFT) publicado por el usuario Kasumiko sobre el modelo base HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parametros desarrollado por Hugging Face. El repositorio contiene unicamente los pesos del adaptador, no el modelo completo, y esta pensado para cargarse junto al checkpoint base mediante la libreria `peft` y `transformers`.

El modelo hereda la funcion del base: generacion de texto conversacional en un rango de tamano muy pequeno, orientado a entornos con recursos limitados (CPU, GPUs de gama baja, dispositivos edge). SmolLM2-360M-Instruct es conocido por su ventana de contexto de 8.192 tokens y su entrenamiento sobre un corpus de billones de tokens, pero el adaptador en si no documenta cambios sobre esas capacidades.

La relevancia de esta publicacion es limitada en el momento actual: el repositorio no incluye model card sustantiva (la plantilla aparece sin rellenar), no declara licencia, idiomas ni datos de entrenamiento, y registra cero descargas y cero likes. Se trata, por tanto, de un artefacto experimental o de un ejercicio de fine-tuning (posiblemente asociado a un curso, por el prefijo "AI509") cuya evaluacion practica exige remitirse al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base SmolLM2-360M-Instruct); el repositorio contiene un adaptador LoRA |
| Parametros totales | 360M en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el modelo base SmolLM2-360M-Instruct declara 8.192 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.21.2, transformers |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Tamano del repositorio | 0,0 GB (adaptador de pesos ligeros) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-360M-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activaciones SwiGLU y embeddings ligados, disenado por Hugging Face para inferencia eficiente en dispositivos con poca memoria. El modelo base fue entrenado sobre un corpus multibillon de tokens (aproximadamente 4 billones en la familia SmolLM2) con una fase posterior de instruccion y alineacion (SFT y DPO), segun la documentacion publica de Hugging Face.

Sobre el adaptador no hay informacion tecnica disponible: la model card es una plantilla sin completar y no especifica dataset de entrenamiento, numero de pasos, rango del LoRA, alpha, modulos objetivo ni hiperparametros. Tampoco se documenta si hubo entrenamiento supervisado, DPO u otra tecnica de alineacion. Cualquier afirmacion sobre el proceso de ajuste seria especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instruido.
- Razonamiento basico y respuesta a instrucciones en tareas sencillas, limitado por el tamano de 360M.
- Generacion de codigo y matematicas elementales, con fiabilidad baja en problemas complejos.
- Soporte de tool calling: no documentado en el adaptador; el modelo base SmolLM2-Instruct incorpora plantillas de chat pero no un protocolo de function calling robusto.
- Capacidades de agente y razonamiento multi-paso: no documentadas y poco realistas a este tamano.
- Capacidades multilingues: no disponibles en la ficha; el base esta principalmente orientado al ingles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido de chatbots: el adaptador permite experimentar con un asistente conversacional en local sobre el base de 360M, util para validar pipelines de `transformers` + `peft` antes de escalar a modelos mayores.
- Inferencia en CPU o dispositivos de bajos recursos: al combinarse con el base cuantizado, el conjunto cabe en menos de 1 GB de RAM, lo que permite desplegar demos en portatiles o Raspberry Pi.
- Educacion y experimentacion con LoRA: el repositorio sirve como ejemplo practico de publicacion de adaptadores PEFT y de carga con `PeftModel.from_pretrained`.
- Generacion de texto auxiliar offline: resumenes cortos, reescritura de frases o clasificacion ligera en entornos sin conectividad.
- Filtrado y etiquetado de datos a gran escala: con throughput alto en CPU, puede usarse para preetiquetar corpus antes de una revision humana.
- Pruebas de integracion en pipelines de Hugging Face: validar el flujo de carga de adaptadores, plantillas de chat y tokenizador del base en entornos CI.
- Base para fine-tuning adicional: punto de partida para experimentos de ajuste sobre dominios concretos, dado el bajo coste computacional del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 ocupa aproximadamente 0,7 GB; en cuantizacion de 8 bits alrededor de 0,4 GB, y en 4 bits unos 0,2 GB. El adaptador anade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, T4). Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU.
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador; conversion a GGUF mediante `llama.cpp` o `Ollama` requiere fusionar previamente el adaptador con el base; `vLLM` y `TGI` admiten adaptadores LoRA en algunos casos, aunque no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles para el adaptador; en el base de 360M se esperan decenas de tokens por segundo en CPU moderna y cientos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kasumiko/AI509-SmolLM2-360M-Instruct (adaptador) | 360M (base) | no disponible (base: 8.192) | no disponible | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | 8.192 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.1B | 2.048 | Apache 2.0 | Hugging Face |

El adaptador no aporta ventajas medibles frente al base sin una evaluacion publica; para uso en produccion conviene partir directamente de SmolLM2-360M-Instruct o de alternativas con licencia y benchmarks documentados.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre datos de entrenamiento, sesgos, evaluacion ni uso previsto.
- Licencia no declarada: no se puede garantizar el uso comercial del adaptador; el base es Apache 2.0, pero el adaptador anade incertidumbre legal.
- Riesgo elevado de alucinacion y errores facticos, inherente a un modelo de 360M.
- Capacidad limitada de razonamiento multi-paso, matematicas y codigo complejo.
- Idiomas no declarados; se espera un rendimiento mucho mejor en ingles que en castellano.
- Sin descargas ni validacion de la comunidad: no hay evidencia de calidad del ajuste.
- El adaptador debe cargarse junto al base exacto `HuggingFaceTB/SmolLM2-360M-Instruct`; usar otro checkpoint puede producir resultados incorrectos.
- No apto para produccion sin una evaluacion propia y sin fusionar y validar el modelo resultante.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Kasumiko/AI509-SmolLM2-360M-Instruct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de SmolLM2: https://github.com/huggingface/smollm
