# darwinz/risklens-analyst-qwen2.5-1.5b-lora

## Resumen

RiskLens Analyst es un conjunto de dos adaptadores LoRA (PEFT) entrenados sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct (revisión 989aa7980e4cf806f80c7fef2b1adb7bc71aa306), publicados por el usuario darwinz. El adaptador recibe una nota de defecto de producto junto con evidencia recuperada y genera un informe breve de análisis de causa raíz estructurado en siete encabezados fijos, citando la evidencia por identificador de fuente. Se trata de un proyecto de fin de curso (capstone), no de un modelo de propósito general ni de una herramienta de seguridad.

El repositorio contiene dos variantes: `analyst-lora-adapter/` (tasa de aprendizaje 2e-4, rol de "Analyst") y `analyst-lora-adapter-lr1e-4/` (tasa de aprendizaje 1e-4, ablación en la que solo cambia la tasa de aprendizaje). El entrenamiento se realizó con QLoRA sobre 183 filas sintéticas. El tamaño del repositorio es de 0,2 GB y la licencia es Apache 2.0.

Su relevancia es limitada y acotada: sirve como ejemplo reproducible de ajuste fino con QLoRA para una tarea de análisis de causa raíz con citación de fuentes, pero el conjunto de datos es pequeño y sintético y la evaluación se hizo con un único juez LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1.500 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4 con doble cuantizacion y computo fp16; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El ajuste se realizó con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion, computo en fp16, rango LoRA 16, alpha 32 y dropout 0,05 aplicado sobre las siete proyecciones de atencion y MLP. Se entrenaron 3 épocas con planificador coseno y la perdida se calculo unicamente sobre los tokens del informe generado.

Los datos de entrenamiento constan de 183 filas. Los productos, documentos y notas de defecto son ficticios y fueron redactados por Claude; los informes de referencia los genero Mistral Small 3.2 24B Instruct (Q6_K, ejecutado en local) y despues se verificaron automaticamente y se revisaron. Cada carpeta incluye un `manifest.json` con todos los hiperparametros, el hash de los datos y las versiones de los paquetes, ademas de un `loss_history.json` con el historial de perdida.

## Capacidades

- Generacion de informes de analisis de causa raiz con siete encabezados fijos a partir de una nota de defecto y evidencia recuperada.
- Citacion de la evidencia por identificador de fuente dentro del informe.
- Ajuste fino especializado en una tarea concreta de analisis de defectos de producto.
- No se documentan capacidades de tool calling, function calling, uso como agente ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan modos de pensamiento (etiquetas think), vision ni audio.

## Casos de uso

- Analisis de causa raiz en postventa: dado un informe de defecto de producto y documentos tecnicos recuperados, el adaptador redacta un informe estructurado con siete secciones y cita las fuentes por identificador, lo que facilita la revision por parte de un ingeniero de calidad.
- Clasificacion y documentacion de incidencias en fabricacion: se puede encadenar un recuperador (RAG) que aporte manuales y ordenes de servicio y usar el adaptador para sintetizar la hipotesis de causa raiz con trazabilidad de fuentes.
- Generacion de borradores para equipos de garantia: el modelo produce un borrador de informe que un tecnico revisa antes de comunicar al cliente, reduciendo el tiempo de redaccion.
- Evaluacion de reproducibilidad de ajustes LoRA: el repositorio incluye dos variantes con distinta tasa de aprendizaje y manifiestos con hashes, lo que permite reproducir y comparar el efecto de la tasa de aprendizaje en una tarea concreta.
- Prototipado academico de pipelines QLoRA: sirve como referencia didactica de configuracion (rango 16, alpha 32, NF4, perdida solo en tokens de salida) para tareas de generacion estructurada.
- Extraccion de citas de evidencia en flujos de auditoria: el requisito de citar por identificador de fuente permite construir verificaciones automaticas de que cada afirmacion del informe esta respaldada por un documento recuperado.
- No se recomienda su uso en atencion al cliente automatizada ni en tareas generales, dado el alcance acotado y el tamano reducido del conjunto de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion se realizo con un unico juez LLM, sin cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un modelo de 1.500 millones de parametros, la inferencia en fp16 requiere aproximadamente 3-4 GB de VRAM; en cuantizacion 4-bit, del orden de 1-2 GB. Estas cifras son estimaciones basadas en el tamano del modelo base, no datos publicados.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) deberia poder ejecutar el modelo base en cuantizacion 4-bit; para fp16 se recomienda al menos 6-8 GB (RTX 3060 Ti, RTX 4070). No se proporcionan datos especificos para A100 o H100.
- Cabe en GPU consumer: si, con cuantizacion adecuada.
- Opciones de despliegue: carga mediante PEFT con `PeftModel.from_pretrained(base, "<repo>", subfolder="analyst-lora-adapter", revision="<commit>")`; el modelo base puede servirse con vLLM, llama.cpp u Ollama, pero la informacion proporcionada no documenta integraciones especificas con el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros adaptadores o modelos de la misma categoria.

## Limitaciones y advertencias

- Conjunto de entrenamiento pequeno (183 filas) y completamente sintetico: los productos, documentos y notas de defecto son ficticios, lo que limita la generalizacion a datos reales.
- Evaluacion realizada por un unico juez LLM, sin metricas independientes ni conjuntos de validacion publicados.
- Debilidad conocida y probada de forma separada: una nota que mencione un numero de modelo similar pero distinto puede recibir igualmente las piezas y la garantia del modelo documentado, es decir, el modelo puede confundir referencias cercanas.
- No es una herramienta de seguridad; no debe usarse para decisiones criticas sin revision humana.
- Riesgo de alucinacion inherente a un modelo de 1.500 millones de parametros ajustado con datos sinteticos; las citas por identificador de fuente ayudan a detectarlo, pero no lo eliminan.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado fuera del idioma de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- El repositorio no incluye el modelo base, solo los adaptadores; es necesario descargar Qwen/Qwen2.5-1.5B-Instruct en la revision indicada.

## Enlaces

- Hugging Face: https://huggingface.co/darwinz/risklens-analyst-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
