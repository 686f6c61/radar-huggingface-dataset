# Dina19/recipe-lora-adapters

## Resumen

Recipe LoRA adapters es una coleccion de cinco adaptadores LoRA (PEFT) entrenados sobre Llama 3.2 3B para la generacion de recetas de cocina a partir del dataset RecipeNLG. El repositorio lo publica el usuario Dina19 y no contiene pesos completos, sino unicamente los adaptadores (unos pocos MB cada uno) que deben cargarse sobre el modelo base de Meta, en sus variantes Instruct y no-Instruct distribuidas por Unsloth.

El interes del repositorio es doble. Por un lado, ofrece un caso practico de ajuste fino de bajo coste sobre un modelo de 3.000 millones de parametros, ejecutable en hardware de consumo. Por otro, incluye un ablation de rango (r = 8, 16 y 32) con evaluacion cuantitativa sobre 50 prompts, lo que permite comprobar empiricamente que incrementar el rango no aporta mejoras significativas en esta tarea y que r = 8 es suficiente.

La relevancia actual reside en que documenta un flujo completo de personalizacion de un LLM pequeno para un dominio concreto (recetas), con metricas ROUGE y BLEU frente al modelo base y con recomendaciones explicitas de uso segun la variante del modelo. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y su evaluacion se limita a metricas automaticas de solapamiento, no a calidad culinaria real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.2 3B |
| Parametros totales | No disponible para los adaptadores; el modelo base Llama 3.2 3B tiene 3.210 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | No disponible; el entrenamiento se realizo con el modelo base en 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptadores PEFT) |

Parametros entrenables por adaptador: 2.293.760 (r = 8), 4.587.520 (r = 16) y 9.175.040 (r = 32), con alpha = 32 y modulos objetivo `q_proj` y `v_proj`.

## Arquitectura y entrenamiento

Los adaptadores aplican LoRA sobre las proyecciones de query y value de la atencion del transformer Llama 3.2 3B. Se entrenaron con la libreria PEFT sobre las versiones de Unsloth del modelo base, manteniendo este en 16 bits. El dataset de entrenamiento es RecipeNLG, un corpus de recetas de cocina en ingles. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un ajuste supervisado sobre un corpus de recetas, lo mas probable es que se haya usado entrenamiento supervisado clasico, aunque este extremo no se confirma.

La innovacion tecnica destacable no esta en la arquitectura, sino en el diseno experimental: el repositorio incluye un ablation de rango con tres configuraciones (r = 8, 16 y 32) evaluadas sobre los mismos 50 prompts, con comparaciones pareadas que muestran diferencias no significativas (p entre 0,26 y 0,87 para ROUGE-L y BLEU). Ademas, se incluye una variante entrenada solo con el titulo de la receta como prompt (`recipe-lora-3b-instruct-v2-title-only`), lo que permite generar recetas a partir de una entrada minima.

## Capacidades

- Generacion de texto especializada en recetas de cocina en ingles a partir de un titulo o de una peticion conversacional.
- Generacion de recetas completas con ingredientes, cantidades y pasos de preparacion, entrenada sobre RecipeNLG.
- Soporte de chat multi-turno en las cuatro variantes basadas en Llama-3.2-3B-Instruct, mediante la plantilla de chat del modelo base.
- Generacion a partir de un unico titulo en la variante `recipe-lora-3b-instruct-v2-title-only`.
- Capacidades generales heredadas del modelo base Llama 3.2 3B: generacion de texto, razonamiento basico y comprension lectora en ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de recetas para blogs y webs culinarias: el adaptador `recipe-lora-3b-r8` produce recetas estructuradas en ingles a partir de un titulo o una peticion, con un coste de inferencia bajo al ejecutarse sobre un modelo de 3B.
- Prototipado de asistentes de cocina: la variante Instruct permite conversaciones multi-turno donde el usuario pide una receta y luego solicita variaciones, al heredar la plantilla de chat del modelo base.
- Generacion masiva de contenido culinario sintetico: el adaptador puede producir lotes de recetas para aumentar un corpus de entrenamiento o para pruebas de carga de una aplicacion, con la advertencia de que el contenido no esta verificado.
- Investigacion sobre ajuste fino eficiente: el repositorio sirve como referencia metodologica para comparar rangos de LoRA en una tarea de dominio, con metricas y comparaciones pareadas ya calculadas.
- Educacion y demostraciones de PEFT: el flujo de carga con `AutoPeftModelForCausalLM` y `subfolder` es un ejemplo minimo y reproducible para ensenar adaptadores LoRA.
- Generacion de recetas a partir de un titulo en pipelines de catalogos: la variante `title-only` encaja en flujos donde solo se dispone del nombre del plato y se necesita una descripcion completa.
- Experimentacion en hardware de consumo: al ser un adaptador sobre un modelo de 3B, puede ejecutarse en GPUs de gama media para pruebas locales.

## Benchmarks y rendimiento

Evaluacion del ablation de rango sobre 50 prompts de test, comparada con el modelo Instruct base sin adaptador:

| Modelo | ROUGE-1 | ROUGE-2 | ROUGE-L | BLEU | Palabras medias | Parametros entrenables |
|---|---|---|---|---|---|---|
| Base (sin adaptador) | 0,3455 | 0,1922 | 0,2800 | 0,1298 | 342,2 | 0 |
| r = 8 (`recipe-lora-3b-r8`) | 0,7025 | 0,5474 | 0,6338 | 0,5373 | 86,4 | 2.293.760 |
| r = 16 (`recipe-lora-3b-instruct`) | 0,7071 | 0,5470 | 0,6352 | 0,5392 | 87,1 | 4.587.520 |
| r = 32 (`recipe-lora-3b-r32`) | 0,7021 | 0,5418 | 0,6288 | 0,5382 | 94,6 | 9.175.040 |

Las comparaciones pareadas entre rangos no muestran diferencias estadisticamente significativas (p entre 0,26 y 0,87 para ROUGE-L y BLEU). El adaptador `recipe-lora-adapter` (sobre el modelo no-Instruct) no esta incluido en esta evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargarse sobre Llama 3.2 3B en 16 bits, se necesitan aproximadamente 6-7 GB de VRAM; en cuantizacion de 4 bits, en torno a 2-3 GB. Los adaptadores en si ocupan unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en 16 bits (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; con cuantizacion de 4 bits, en GPUs de 4-6 GB.
- Opciones de despliegue: el repositorio documenta `peft` + `transformers` + `accelerate`; al ser adaptadores PEFT, pueden fusionarse con el modelo base para usarse con vLLM, llama.cpp u Ollama, aunque estos flujos no se detallan en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recipe LoRA adapters (este) | Adaptadores sobre 3B | No disponible | LoRA sobre Llama 3.2 3B para recetas | Llama 3.2 Community License | Hugging Face (0 descargas) |
| Llama 3.2 3B Instruct (base) | 3.210 millones | No disponible en la informacion | Modelo generalista con instrucciones | Llama 3.2 Community License | Hugging Face (Meta y Unsloth) |
| Adaptadores LoRA genericos sobre Llama 3.2 3B | Variable | Heredado del base | Ajuste fino de dominio | Segun el autor | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos especificos de generacion de recetas en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base y con adaptadores genericos.

## Limitaciones y advertencias

- La evaluacion se realizo solo con 50 prompts y metricas automaticas (ROUGE, BLEU), que miden solapamiento con recetas de referencia y no calidad culinaria real.
- Las recetas generadas no estan verificadas en cuanto a seguridad alimentaria, alergenos, cantidades ni tiempos de coccion; no deben seguirse sin comprobacion.
- Los adaptadores heredan las limitaciones y la licencia de Llama 3.2 (Llama 3.2 Community License), que impone restricciones para uso comercial y requiere el cumplimiento de sus terminos.
- El modelo base es de 3.000 millones de parametros, por lo que su capacidad de razonamiento y su conocimiento general son limitados en comparacion con modelos mayores.
- El idioma soportado es unicamente el ingles; no se documenta soporte multilingue.
- Cada adaptador solo funciona correctamente sobre el modelo base con el que fue entrenado; mezclar adaptadores y bases produce resultados incorrectos.
- El repositorio tiene cero descargas y cero likes, sin validacion externa por parte de la comunidad.
- No se documentan sesgos especificos, pero al entrenarse sobre RecipeNLG puede reflejar los sesgos culinarios y culturales del corpus.
- Riesgo de alucinacion en cantidades, ingredientes y pasos, especialmente en recetas poco representadas en el dataset.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dina19/recipe-lora-adapters
- Modelo base Llama 3.2 3B (Unsloth): https://huggingface.co/unsloth/Llama-3.2-3B
- Modelo base Llama 3.2 3B Instruct (Unsloth): https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Dataset RecipeNLG: no disponible en la informacion proporcionada
- Paper de LoRA: no disponible en la informacion proporcionada
- Repositorio PEFT: no disponible en la informacion proporcionada
