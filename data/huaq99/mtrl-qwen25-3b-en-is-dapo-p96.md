# huaq99/mtrl-qwen25-3b-en-is-dapo-p96

## Resumen

mtrl-qwen25-3b-en-is-dapo-p96 es un adaptador LoRA de traduccion automatica del ingles al islandes, desarrollado por el usuario huaq99 y publicado en Hugging Face. No se trata de un modelo completo, sino de un ajuste fino mediante PEFT sobre el modelo base Qwen/Qwen2.5-3B-Instruct, fijado a una revision concreta (aa8e72537993ba99e69dfaafa59ed015b17504d1). El adaptador esta entrenado con DAPO (un algoritmo de optimizacion por preferencias) y seleccionado sobre 96 ejemplos de desarrollo.

El modelo resuelve un problema acotado: la traduccion de documentos del ingles al islandes en el contexto del proyecto WMT26. Su relevancia es limitada y muy especifica: se trata de un artefacto de investigacion con 15 descargas y sin likes, orientado a la evaluacion comparativa de metodos de alineacion (DAPO) en tareas de traduccion, no a un uso generalista en produccion.

La arquitectura subyacente es la de Qwen2.5-3B-Instruct (transformer decoder-only de 3.000 millones de parametros), pero el adaptador en si solo contiene los pesos LoRA, con un tamano de repositorio de 0,5 GB. El contexto, la cuantizacion y el resto de especificaciones heredan del modelo base, no del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | 3.000 millones (modelo base); el adaptador LoRA no declara su numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (el ejemplo de carga usa torch.float32) |
| Idiomas soportados | ingles (en), islandes (is) |
| Licencia | qwen-research (etiquetada como "other" en los tags) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento se realizo con DAPO (un metodo de optimizacion de preferencias derivado de GRPO) y el checkpoint publicado se selecciono como "comparador DAPO recomendado" sobre 96 ejemplos de desarrollo. La model card indica que el estado del optimizador y del generador de numeros aleatorios se conserva en el archivo de experimentos local del autor, pero no se distribuye en el repositorio de Hugging Face.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del propio DAPO. La evaluacion se realizo sobre 198 documentos reconstruidos del proyecto WMT26, con decodificacion voraz (greedy) segmento a segmento. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de texto del ingles al islandes, tarea principal y unica declarada en el pipeline.
- Generacion de texto heredada del modelo base Qwen2.5-3B-Instruct (no verificada especificamente para este adaptador).
- Razonamiento y codigo: capacidades potenciales del base, no evaluadas ni documentadas para este adaptador.
- Tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas a en e is segun los metadatos del modelo.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica del ingles al islandes: el adaptador puede aplicarse sobre el base para traducir manuales o guias, aunque la evaluacion se limita a documentos del corpus WMT26 y no hay garantia fuera de ese dominio.
- Localizacion de contenido web para el mercado islandes: util para equipos que necesiten un traductor automatico ajustado especificamente a este par de idiomas, con la advertencia de que el islandes es un idioma de bajos recursos y la calidad puede degradarse fuera del dominio de entrenamiento.
- Investigacion en alineacion y optimizacion por preferencias: el adaptador sirve como comparador DAPO de referencia en experimentos academicos sobre traduccion automatica, tal como indica su propia model card.
- Evaluacion comparativa de metodos de ajuste fino: util para reproducir o contrastar resultados de DAPO frente a otros metodos (SFT, DPO) en la tarea en-is.
- Pipeline de traduccion por segmentos: el ejemplo de la model card usa decodificacion voraz segmento a segmento, adecuado para integrarse en un sistema de traduccion por lotes con control de calidad posterior.
- Prototipado de sistemas de traduccion de bajo coste: al ser un adaptador LoRA sobre un modelo de 3B, el coste de inferencia es reducido comparado con modelos mayores, lo que permite desplegarlo en entornos con recursos limitados.
- Generacion de subtitulos o contenido editorial: con revision humana obligatoria, dado el riesgo de errores en un par de idiomas con pocos datos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| BLEU | 22,319 | WMT26, 198 documentos reconstruidos |
| chrF++ | 41,727 | WMT26, 198 documentos reconstruidos |

La model card especifica que se trata de metricas de corpus con decodificacion voraz segmento a segmento, y que no constituyen una clasificacion humana oficial. No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 3.000 millones de parametros en float32 (como en el ejemplo de la model card), el consumo seria elevado; con cuantizacion a 8 o 4 bits cabria en GPUs de consumo, pero no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si con cuantizacion, pero no confirmado por el autor.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mtrl-qwen25-3b-en-is-dapo-p96 | 3B (base) + LoRA | no disponible | qwen-research | Hugging Face, 15 descargas | Adaptador de traduccion en-is con DAPO |
| Qwen/Qwen2.5-3B-Instruct | 3B | no disponible en la informacion | qwen-research | Hugging Face, ampliamente usado | Modelo base sin ajuste de traduccion |
| Otros adaptadores de traduccion en-is | no disponible | no disponible | no disponible | no disponible | No se dispone de comparadores documentados en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre Qwen2.5-3B-Instruct, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: presente en cualquier modelo generativo; en traduccion puede manifestarse como omisiones, adiciones o cambios de sentido, especialmente fuera del dominio WMT26.
- Limitaciones de contexto o idioma: solo se declaran en e is; el islandes es un idioma de bajos recursos y la calidad fuera del dominio de evaluacion no esta garantizada.
- Restricciones de licencia: licencia qwen-research, que restringe el uso comercial; es necesario revisar los terminos del modelo base Qwen2.5-3B-Instruct antes de cualquier despliegue en produccion.
- Caveat importante: el adaptador se selecciono sobre solo 96 ejemplos de desarrollo y se evaluo sobre 198 documentos; el tamano de la evaluacion es reducido y las metricas BLEU/chrF++ no equivalen a una validacion humana.
- El repositorio no incluye el estado del optimizador ni del generador de numeros aleatorios, por lo que la reproducibilidad completa del entrenamiento no esta garantizada desde Hugging Face.
- El ejemplo de carga usa float32, lo que implica un uso de memoria elevado para un modelo de 3B; no se documentan alternativas cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/huaq99/mtrl-qwen25-3b-en-is-dapo-p96
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Paper de DAPO: no disponible en la informacion proporcionada
- Blog o demo del proyecto WMT26: no disponible en la informacion proporcionada
