# kjbhjj74/my-brain-v1

## Resumen

my-brain-v1 es un ajuste fino (fine-tuning) del modelo base unsloth/gemma-4-E2B-it-unsloth-bnb-4bit, publicado por el usuario kjbhjj74 en Hugging Face. Se distribuye principalmente en formato GGUF para su uso con llama.cpp y Ollama, e incorpora tambien pesos en safetensors. El repositorio declara la pipeline image-text-to-text, lo que sugiere capacidad multimodal, aunque la model card no aporta detalles sobre el entrenamiento ni sobre las capacidades reales adquiridas.

El modelo cuenta con aproximadamente 1.235 millones de parametros (1,2 B) y una licencia Apache 2.0. El autor indica que el ajuste y la conversion a GGUF se realizaron con Unsloth, y que se ajusto el comportamiento del token BOS para garantizar la compatibilidad con GGUF. La model card es muy escasa: no documenta el dataset de entrenamiento, el numero de tokens, el proceso de alineacion ni resultados de evaluacion.

La relevancia de esta ficha es limitada y fundamentalmente practica: sirve como ejemplo de publicacion de un ajuste fino pequeno en formato GGUF listo para desplegar en local, pero la falta de documentacion y la inconsistencia entre el nombre del archivo GGUF incluido y el modelo base declarado obligan a tratar el modelo con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de gemma-4-E2B; detalles no disponibles) |
| Parametros totales | 1.235.814.400 (1,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo documentado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino del checkpoint unsloth/gemma-4-E2B-it-unsloth-bnb-4bit, es decir, una variante del Gemma 4 E2B instructiva ya cuantizada en 4 bits por Unsloth. La arquitectura subyacente es un transformer, aunque la model card no especifica ni el numero de capas, ni la dimension oculta, ni el mecanismo de atencion, ni si incorpora componentes de mezcla de expertos. El numero total de parametros (1,2 B) es el unico dato estructural confirmado a partir de los safetensors.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, ni sobre si se aplicaron tecnicas de RLHF, DPO o SFT supervisado. El unico detalle tecnico documentado es que el ajuste y la conversion a GGUF se hicieron con Unsloth, y que se modifico el comportamiento del token BOS para que el modelo funcione correctamente en llama.cpp. La model card menciona un archivo GGUF llamado Llama-3.2-1B-Instruct.Q4_K_M.gguf, lo que resulta incoherente con el modelo base declarado (gemma-4-E2B) y sugiere un posible error de empaquetado o de nomenclatura.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational del repositorio.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque no se detallan las capacidades de vision ni su calidad.
- Compatibilidad con llama.cpp mediante llama-cli (texto) y llama-mtmd-cli (multimodal).
- Compatibilidad con Ollama mediante un Modelfile incluido.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Capacidades multilingues: solo se declara ingles.
- Modo de razonamiento explicito (etiquetas think), audio u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: al ser un modelo de 1,2 B en GGUF Q4_K_M, puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, lo que permite validar flujos conversacionales antes de escalar a modelos mayores.
- Pruebas de integracion con llama.cpp: el repositorio incluye instrucciones para llama-cli y llama-mtmd-cli, por lo que sirve para verificar pipelines de inferencia y de carga de modelos GGUF en entornos de desarrollo.
- Experimentacion multimodal ligera: la pipeline image-text-to-text permite probar entrada de imagenes junto con texto en un modelo pequeno, util para demos de bajo coste.
- Despliegue en dispositivos con recursos limitados: con 1,2 B de parametros y cuantizacion Q4_K_M, el modelo puede caber en GPUs de gama de entrada o incluso en CPU, adecuado para entornos de borde (edge).
- Educacion y aprendizaje: sirve como ejemplo practico de ajuste fino con Unsloth y conversion a GGUF para quienes quieran replicar el flujo de trabajo.
- Evaluacion comparativa de ajustes finos pequenos: util para medir el impacto de un fine-tuning sobre un modelo base de 1,2 B en tareas conversacionales concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,2 B de parametros en Q4_K_M, el peso ronda los 0,7-0,8 GB; con overhead de contexto, se estima un consumo de 1,5-2,5 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); en A100 o H100 el modelo queda sobredimensionado y desaprovechado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), Ollama (Modelfile incluido), y potencialmente vLLM o TGI mediante los pesos safetensors, aunque no se documenta su soporte.
- Latencia y throughput estimados: no disponibles; al ser un modelo pequeno, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| my-brain-v1 | 1,2 B | no disponible | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2 1B Instruct | 1,2 B | 128 K | Llama 3.2 Community | safetensors, GGUF | Hugging Face, Ollama |
| Gemma 2 2B IT | 2,6 B | 8 K | Gemma Terms | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 1.5B Instruct | 1,5 B | 32 K | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |

La comparativa es aproximada: no hay datos de rendimiento publicados para my-brain-v1, por lo que no puede establecerse una comparacion cuantitativa con las alternativas. En cuanto a licencia, Apache 2.0 es mas permisiva que las licencias de Llama y Gemma.

## Limitaciones y advertencias

- Documentacion muy escasa: no se detalla el dataset, el proceso de entrenamiento ni las evaluaciones, lo que impide valorar la calidad del ajuste.
- Inconsistencia en el empaquetado: el archivo GGUF documentado se llama Llama-3.2-1B-Instruct.Q4_K_M.gguf, mientras que el modelo base declarado es gemma-4-E2B, lo que genera dudas sobre que pesos contiene realmente el repositorio.
- Riesgo de alucinacion: no cuantificado; al ser un modelo pequeno, la tasa de alucinacion puede ser elevada en tareas de conocimiento factual.
- Idiomas: solo se declara ingles, sin garantias de rendimiento en castellano u otros idiomas.
- Contexto: no documentado, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (gemma-4-E2B) puede estar sujeto a terminos adicionales de Google que el autor no menciona; conviene verificar la licencia del modelo base antes de un uso comercial.
- Uso en produccion: no recomendado sin una evaluacion previa propia, dada la falta de benchmarks y la incoherencia del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/kjbhjj74/my-brain-v1
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
