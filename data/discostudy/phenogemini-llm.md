# DISCOStudy/PhenoGemini-LLM

## Resumen

PhenoGemini-LLM es un modelo especializado en diagnostico de enfermedades geneticas desarrollado por DISCOStudy. Se construye mediante ajuste fino (fine-tuning) de Qwen/Qwen3-30B-A3B-Thinking-2507, un modelo MoE de la familia Qwen3, y su tarea consiste en priorizar genes candidatos como causa de una enfermedad a partir de la informacion fenotipica del paciente.

El modelo no genera texto libre: realiza un ranking en el subespacio de tokens de genes sobre los logits de la ultima posicion, devolviendo una lista priorizada de genes con sus puntuaciones. Para ello amplia la arquitectura MoE con 8 expertos adicionales especificos de genes (total 136 expertos) y un vocabulario de tokens de genes entrenado. El flujo de uso combina un prompt generado con PhenoGemini Atlas (que incluye "twin patients" recuperados de literatura) con inferencia sobre los pesos base mas un adaptador LoRA.

Es relevante ahora porque representa un enfoque poco comun de adaptacion de LLMs a tareas medicas estructuradas: en lugar de dialogo clinico abierto, se emplea decodificacion restringida a un vocabulario cerrado de genes. La version publicada en diciembre de 2026 se entreno solo con la perdida de prediccion de genes (sin perdida de router). La licencia es MIT y el modelo esta disponible en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 136 expertos (128 originales de Qwen3-MoE + 8 expertos de genes anadidos) |
| Parametros totales | 30B (heredado del modelo base Qwen3-30B-A3B-Thinking-2507; no disponible el desglose exacto tras el ajuste) |
| Parametros activos | 3B (según el modelo base Qwen3-30B-A3B) |
| Longitud de contexto | no disponible (no se especifica en la model card; heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 y adaptador LoRA; no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos base en `PhenoGemini-LLM/base_model/` y adaptador LoRA en `PhenoGemini-LLM/lora_adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Thinking-2507, un transformer de mezcla de expertos (MoE) con 30B parametros totales y 3B activos. Sobre esa base se amplia la capa MoE a 136 expertos: los 128 originales mas 8 expertos adicionales especializados en genes. Ademas se extiende el vocabulario con tokens de genes con el prefijo `<|PhenoGemini-Special-Token-Entrez-ID-`, y se entrenan las filas correspondientes de los embeddings, de `lm_head`, las filas de compuerta (router-gate) de los 8 expertos de genes y los propios expertos. Las capas de atencion se ajustan mediante un adaptador LoRA con r=16, alpha=32 sobre las proyecciones q/k/v/o.

La version distribuida en diciembre de 2026 se entreno unicamente con la perdida de prediccion de genes (sin perdida de router), segun indica la model card. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. En inferencia, el modelo no produce texto libre: toma los logits de la ultima posicion, aplica una mascara para restringir el espacio a los tokens de genes y ordena los genes candidatos por logit descendente.

## Capacidades

- Ranking de genes candidatos: prioriza genes posiblemente patogenicos a partir de descripciones fenotipicas del paciente, mediante ranking en el subespacio de tokens de genes.
- Decodificacion restringida: la salida no es texto libre sino una lista ordenada de tokens de genes con sus logits, lo que evita alucinacion de texto clinico no verificado.
- Integracion con PhenoGemini Atlas: el prompt se construye con pacientes similares ("twin patients") recuperados de la literatura y anexados al prompt final.
- Procesamiento de prompts largos con contexto del paciente y de casos similares (longitud exacta de contexto no disponible).
- Modo thinking heredado del modelo base: el pipeline de ejemplo inserta la etiqueta de cierre de razonamiento en el prompt antes de la fase de prediccion.
- Capacidades multilingues limitadas al ingles segun la model card.
- Tool calling, function calling, agentes y vision: no documentados en la informacion disponible.

## Casos de uso

- Priorizacion de genes candidatos en diagnostico genetico: dado un paciente con fenotipos descritos en HPO, el modelo devuelve una lista ordenada de genes candidatos que un genetista clinico puede revisar, acelerando el triaje de paneles y exomas.
- Apoyo a la interpretacion de variantes: el ranking de genes se combina con las variantes detectadas en secuenciacion para priorizar las que caen en genes con puntuacion alta del modelo.
- Investigacion en enfermedades raras: con cohortes pequenas, el modelo puede sugerir genes recurrentes a partir de similitudes fenotipicas entre pacientes, utilizando los "twin patients" recuperados por PhenoGemini Atlas.
- Integracion en pipelines bioinformaticos: los logits por token de gen pueden exportarse como puntuaciones numericas y combinarse con otros predictores (anotaciones de variantes, frecuencias poblacionales) en un sistema de puntuacion compuesto.
- Evaluacion retrospectiva de casos resueltos: se puede ejecutar el modelo sobre casos con diagnostico conocido para medir la posicion del gen causal en el ranking y calibrar umbrales.
- Generacion de hipotesis en estudios de asociacion fenotipo-gen: los genes mas rankeados para un conjunto de fenotipos pueden servir como candidatos para validacion experimental o analisis de enriquecimiento.
- Herramienta docente en genetica clinica: mostrar como un modelo apoya la priorizacion de genes y discutir aciertos y errores del ranking en casos de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 y 30B parametros totales, se requiere en torno a 60 GB de VRAM para cargar los pesos; no se documentan cuantizaciones oficiales que reduzcan este requisito.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"` para bfloat16. No se documentan pruebas en GPU de consumo.
- GPU de consumo: no cabe en GPU de consumo tipica en bfloat16 por el tamano del modelo (30B parametros); no se ofrecen pesos cuantizados en la informacion disponible.
- Opciones de despliegue: la model card muestra inferencia con `transformers >= 4.56`, `peft >= 0.17`, `accelerate` y `torch`, cargando pesos base y adaptador LoRA sin fusionar. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de integridad: el repositorio ocupa 194.3 GB, por lo que se requiere espacio en disco significativo ademas de la VRAM.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (LLM genetico con ranking en espacio de tokens de genes). Como referencia, el modelo base empleado es Qwen3-30B-A3B-Thinking-2507, de la familia Qwen3 MoE con 30B parametros totales y 3B activos. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El modelo base debe usarse siempre junto con el adaptador LoRA: las capas de atencion se ajustaron mediante LoRA y `base_model/` por si solo esta incompleto.
- Los IDs de tokens de genes son especificos de este tokenizador; es obligatorio usar el tokenizador en `PhenoGemini-LLM/tokenizer/`.
- El prompt pasado al modelo no debe terminar con espacios, saltos de linea ni espacios en blanco extra al final, porque el ranking depende del token predicho en la ultima posicion.
- La salida es una lista rankeada de genes, no un diagnostico ni una explicacion clinica; su uso en produccion clinica requiere validacion y supervision medica.
- Riesgo de sesgo hacia genes o fenotipos sobrerrepresentados en los datos de entrenamiento y en la literatura recuperada por PhenoGemini Atlas; no se documentan analisis de sesgo.
- Idioma soportado: solo ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por decisiones clinicas derivadas del uso del modelo.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia de alto rendimiento; el despliegue se limita al pipeline de referencia con transformers y peft.
- El numero de descargas (18) y de likes (0) sugiere una adopcion muy temprana: no hay evidencia externa publica de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DISCOStudy/PhenoGemini-LLM
- Repositorio GitHub del proyecto: https://github.com/discostudy/phenogemini
- Plataforma PhenoGemini Atlas: https://phenogemini.org/
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
