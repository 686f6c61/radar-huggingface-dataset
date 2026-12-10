# bogdan-radulescu/qwen4-35B-A3B-asym-GGUF

## Resumen

Qwen4-35B-A3B-asym-GGUF es una cuantización asimétrica de 2 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el desarrollador independiente bogdan-radulescu. No es un modelo nuevo, sino una reingeniería del proceso de cuantización: en lugar de comprimir todos los expertos del MoE con más agresividad, parte de una cuantización de mayor precisión (`UD-IQ2_XXS` de Unsloth) y reduce el número de expertos enrutados por capa de 256 a 224, eliminando los 32 menos utilizados según cuatro matrices de importancia (incluida una calibrada sobre texto en rumano). El resultado ocupa 10,2 GB en memoria, frente a los 10,8 GB de la alternativa pública `UD-IQ1_M`, con una fidelidad notablemente superior en rumano y código.

El modelo base es un transformer con arquitectura MoE (mixture of experts), 51.488.912.512 parámetros totales y aproximadamente 3B activos por token (de ahí el sufijo A3B), con capacidades multimodales de imagen a texto y una tabla de búsqueda n-gram (PLE) de 11,5 GB que se mapea en memoria y no requiere residir en RAM ni VRAM. Está orientado a inglés, rumano y código, y su propósito declarado es ejecutar el modelo más capaz posible en hardware con memoria limitada, como un portátil con GPU integrada y unos 11 GB de memoria gráfica utilizable.

La relevancia actual reside en su enfoque metodológico: demuestra que la poda de expertos guiada por dominio, combinada con una cuantización de mayor precisión por peso, puede superar a la cuantización uniforme agresiva en el mismo presupuesto de memoria. Todas las mediciones se realizaron con llama.cpp sobre una Intel Iris Xe, lo que lo convierte en una referencia práctica para despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tabla n-gram (PLE) y capacidades multimodales imagen-texto |
| Parametros totales | 51.488.912.512 (dato de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (sufijo A3B); 8 expertos enrutados de 256 por capa en el modelo original, 224 tras la poda |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS / IQ2_XS / IQ2_S / IQ3_XXS en expertos enrutados; Q4_K a Q8_0, BF16 y F32 en atención, hiperconexiones, expertos compartidos y normas; IQ4_NL en tabla n-gram; router en F32 |
| Idiomas soportados | Inglés y rumano (según model card); chino, japonés y polaco quedan fuera de su ámbito y rinden peor que UD-IQ1_M |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con mezcla de expertos: 256 expertos enrutados por capa, de los cuales se activan 8 por token, lo que da lugar a unos 3B parámetros activos sobre 51,5B totales. Incluye además expertos compartidos, hiperconexiones, un bloque de predicción multi-token (MTP) y una tabla de búsqueda n-gram (PLE) de 11,5 GB. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La innovación de esta publicación no está en el entrenamiento, sino en la cuantización. Se parte de los expertos enrutados de la cuantización `UD-IQ2_XXS` de Unsloth (aproximadamente 2,3 bits por peso), se eliminan los 32 expertos menos usados por capa (de 256 a 224) y se recorta el router para que coincida. La selección de expertos se basa en cuatro matrices de importancia: tres públicas (mradermacher, pcuenq y la calibración propia de Unsloth) y una calculada sobre texto rumano (Wikipedia y literatura). Un experto se conserva si es relevante para cualquiera de esos dominios. Los 32 expertos eliminados por capa gestionaban entre el 1,4% y el 2,9% del enrutamiento en los conjuntos públicos y el 0,6% en rumano. No hay recuantización: cada experto es una franja contigua de bloques de cuantización, por lo que la eliminación es un corte a nivel de byte del archivo original. También se elimina el bloque MTP.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en inglés y rumano.
- Generación y comprensión de código, con fidelidad medida frente al modelo completo.
- Procesamiento de imagen a texto (pipeline image-text-to-text), heredado del modelo base.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües limitadas a inglés y rumano como idiomas objetivo; el resto de idiomas no está calibrado y puede degradarse.
- Ejecución en llama.cpp con soporte de mapeo en memoria de la tabla n-gram, lo que reduce los requisitos de RAM y VRAM.

## Casos de uso

- Asistencia conversacional en rumano en hardware de consumo: el modelo mantiene una divergencia KL de 0,357 frente al Q8_0 en rumano, un 22% mejor que la alternativa del mismo tamaño, lo que lo hace adecuado para chatbots y asistentes en este idioma sobre portátiles con GPU integrada.
- Generación de código en entornos con memoria limitada: con una divergencia KL de 0,227 en código y 89,7% de acuerdo en el token superior, puede emplearse para autocompletado y generación de fragmentos en editores o pipelines locales sin GPU dedicada.
- Despliegue en portátiles con GPU integrada: el objetivo declarado es Fono, un proyecto que busca ejecutar el modelo más capaz posible en unos 11 GB de memoria gráfica utilizable; encaja en equipos como el Intel i7-1255U con Iris Xe y 16 GB de RAM.
- Procesamiento de documentos con imágenes: al heredar el pipeline image-text-to-text del modelo base, puede emplearse para extraer y resumir información de capturas, formularios o documentos escaneados en inglés y rumano.
- Prototipado e investigación sobre cuantización: sirve como referencia reproducible para estudiar el compromiso entre poda de expertos, bits por peso y fidelidad medida mediante divergencia KL.
- Inferencia en local con llama.cpp: al estar en formato GGUF y requerir solo 10,2 GB de pesos cargados, se integra en flujos de trabajo con llama.cpp y herramientas compatibles, sin necesidad de infraestructura de servidor.
- Traducción y redacción técnica inglés-rumano: la calibración específica en rumano y la conservación de expertos relevantes para ese idioma lo hacen útil para tareas de traducción y generación de contenido técnico en la pareja inglés-rumano.

## Benchmarks y rendimiento

Divergencia KL y acuerdo en el token superior frente a la referencia Q8_0, sobre texto no utilizado en la calibración ni en el ranking de expertos (14 fragmentos de 512 tokens por idioma, unos 3.600 tokens puntuados por idioma). La memoria indicada es el tamaño del archivo menos la tabla n-gram mapeada en memoria.

| Quant | Memoria | Inglés (KL / acuerdo) | Rumano (KL / acuerdo) | Código (KL / acuerdo) |
|---|---:|---|---|---|
| Unsloth UD-IQ2_XXS (original) | 11,9 GB | 0,244 / 80,3% | 0,353 / 75,7% | 0,216 / 90,4% |
| **Esta build** | **10,2 GB** | 0,283 / 79,1% | **0,357 / 76,6%** | **0,227 / 89,7%** |
| Unsloth UD-IQ1_M (original) | 10,8 GB | 0,284 / 78,0% | 0,459 / 74,5% | 0,259 / 89,2% |
| Unsloth UD-IQ1_S (original) | 9,8 GB | 0,364 / 75,7% | 0,526 / 72,5% | 0,304 / 88,0% |

Velocidad medida en una Intel Iris Xe (iGPU Vulkan) con llama.cpp b13004: 70,6 tok/s en prompt y 7,3 tok/s en generación, idéntica a la de UD-IQ1_M (70,4 / 7,3). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,2 GB de pesos cargados en memoria; el archivo completo ocupa 21,7 GB en disco, de los cuales 11,5 GB corresponden a la tabla n-gram, que se mapea en memoria y se lee por filas, por lo que no necesita caber en RAM ni VRAM.
- GPU recomendadas: el autor lo validó en una Intel Iris Xe (iGPU) con Vulkan; por presupuesto de memoria, encaja en GPUs de consumo con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB de VRAM; en tarjetas de 8 GB requeriría gestión de memoria adicional o una cuantización más agresiva.
- Opciones de despliegue: llama.cpp (versión b13004 o superior según las pruebas del autor); compatibilidad con endpoints no verificada en detalle.
- Latencia y throughput estimados: 70,6 tok/s de prompt y 7,3 tok/s de generación en Intel i7-1255U con Iris Xe y 16 GB de RAM; en GPUs dedicadas el rendimiento será sustancialmente mayor, aunque no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Memoria | Rumano (KL) | Código (KL) | Inglés (KL) | Licencia |
|---|---:|---:|---:|---:|---|
| **Esta build** | 10,2 GB | 0,357 | 0,227 | 0,283 | Apache 2.0 |
| Unsloth UD-IQ1_M | 10,8 GB | 0,459 | 0,259 | 0,284 | Apache 2.0 |
| Unsloth UD-IQ1_S | 9,8 GB | 0,526 | 0,304 | 0,364 | Apache 2.0 |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,353 | 0,216 | 0,244 | Apache 2.0 |

Frente a UD-IQ1_M, la alternativa más cercana en tamaño, esta build reduce la divergencia un 22% en rumano y un 12% en código, con inglés prácticamente igual y mayor acuerdo en el token superior en los tres ámbitos. Frente a su modelo padre UD-IQ2_XXS, pierde algo de fidelidad en inglés (0,244 a 0,283) a cambio de 1,7 GB menos de memoria, manteniendo rumano y código casi intactos.

## Limitaciones y advertencias

- Idiomas fuera de ámbito: chino, japonés y polaco rinden peor que UD-IQ1_M según el propio autor; no debe usarse como modelo multilingüe general.
- La poda de expertos elimina entre el 1,4% y el 2,9% del enrutamiento en los conjuntos públicos y el 0,6% en rumano, lo que puede afectar a dominios no cubiertos por las matrices de importancia utilizadas.
- La fidelidad en inglés es inferior a la de su modelo padre UD-IQ2_XXS (KL 0,283 frente a 0,244); si se dispone de memoria suficiente, el padre es preferible para inglés.
- Riesgo de alucinación: no cuantificado en la información disponible; es inherente al modelo base y puede amplificarse por la cuantización de 2 bits.
- Longitud de contexto: no disponible en la información proporcionada; conviene verificarla antes de desplegar en producción con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El rendimiento medido corresponde a una iGPU Intel con llama.cpp b13004; en otras configuraciones de hardware o versiones del runtime los resultados pueden variar.
- Soporte de tool calling y de agentes no está confirmado explícitamente en la model card; verificar antes de integrarlo en pipelines que dependan de estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bogdan-radulescu/qwen4-35B-A3B-asym-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto Fono: https://github.com/bogdanr/fono
