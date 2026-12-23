# GokhanCalkap/Llama-3.2-3B-Instruct-math-fable-repaired

## Resumen

Llama-3.2-3B-Instruct-math-fable-repaired es un artefacto de investigacion publicado por GokhanCalkap que aplica una edicion de pesos sin entrenamiento (training-free) sobre Llama-3.2-3B-Instruct de Meta. El punto de partida es un fine-tune matematico de MergeBench (`MergeBench/Llama-3.2-3B-Instruct_math`, entrenado sobre DART-Math durante dos epocas), que mejoro GSM8K pero degradó la capacidad de seguir instrucciones. La edicion consiste en conservar los cambios del fine-tune unicamente en 36 tensores (las MLP de los bloques 12 a 23) y recuperar los pesos del modelo base en los otros 218 tensores.

El modelo resuelve un problema concreto de la investigacion en merging de modelos: como retener la ganancia de una tarea especifica sin arrastrar el coste en instrucciones generales. La regla de edicion es `θ = θ_base + λ · (θ_fine-tune − θ_base)` por tensor, con λ = 1 en `mlp.gate_proj`, `mlp.up_proj` y `mlp.down_proj` de los bloques 12–23 y λ = 0 en el resto. No hay pasos de gradiente; la ubicacion de la edicion la decidio un editor LLM (Claude, modelo `claude-fable-5-2`) a partir de mediciones de sondas en forward-pass sobre items de desarrollo.

Es relevante ahora porque documenta un resultado medido y pre-registrado con intervalos bootstrap pareados, y porque el repositorio incluye `recipe.json` con la regla, las revisiones y los SHA-256 de los pesos de entrada y salida, de modo que el modelo se puede reconstruir desde los dos modelos publicos en menos de un minuto en CPU. El autor advierte explicitamente de que no es una mejora general sobre Llama-3.2-3B-Instruct, sino un artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, con GQA y RoPE) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en safetensors y la inferencia de referencia usa bfloat16 |
| Idiomas soportados | en |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (libreria transformers) |

Otros metadatos del Hub: pipeline `text-generation`, tamano del repositorio 6.4 GB, 600 descargas, 0 likes, etiquetas `merge`, `weight-editing`, `training-free`, `conversational`, `text-generation-inference`, `endpoints_compatible`. Modelos base declarados: `meta-llama/Llama-3.2-3B-Instruct` y `MergeBench/Llama-3.2-3B-Instruct_math`, con relacion `merge`.

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.2-3B-Instruct sin modificaciones estructurales: transformer decoder-only con atencion por grupos de consultas (GQA) y embeddings de 128.256 filas. El modelo no se entrena: no hay ningun paso de gradiente. La edicion se aplica tensor a tensor sobre los pesos del modelo base, sustituyendo la diferencia del fine-tune por cero en 218 tensores y manteniendola integra (λ = 1) en 36 tensores correspondientes a `mlp.gate_proj`, `mlp.up_proj` y `mlp.down_proj` de los bloques 12 a 23.

El fine-tune de partida (`MergeBench/Llama-3.2-3B-Instruct_math`, revision `5983110e`) fue entrenado por los autores de MergeBench sobre DART-Math durante dos epocas, segun su configuracion. Los pesos base se tomaron del espejo `unsloth/Llama-3.2-3B-Instruct` en la revision `006f5dcd`, cuyos dos ficheros de pesos tienen el mismo SHA-256 que los de Meta. El embedding es el del base (se descartan las 64 filas de relleno del fine-tune), por lo que el tokenizer y la plantilla de chat son los de Llama-3.2-3B-Instruct. La seleccion de que tensores editar se hizo con un editor LLM que razono sobre mediciones de sondas de forward-pass componente a componente en items de desarrollo; su lectura fue que el habito de escribir la respuesta en `\boxed{}` reside en las MLP de los bloques 12–23, mientras que los bloques 8–11 concentran la mayor parte del dano en seguimiento de instrucciones. El editor tenia un presupuesto de dos candidatos y este es el primero. El repositorio incluye `recipe.json` con la regla, las revisiones y los hashes.

## Capacidades

- Generacion de texto conversacional con la misma interfaz y plantilla de chat que Llama-3.2-3B-Instruct.
- Razonamiento aritmetico y resolucion de problemas de matemáticas de primaria (GSM8K), con tendencia a presentar la respuesta final en formato `\boxed{}`.
- Seguimiento de instrucciones (IFEval) recuperado casi por completo respecto al fine-tune matematico de partida.
- Generacion de codigo: evaluado con HumanEval+ en items de desarrollo, sin efecto lateral detectado frente al base.
- Conocimiento general: evaluado con MMLU-Pro en items de desarrollo, sin efecto lateral detectado frente al base.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Investigacion en merging de modelos y edicion de pesos: el modelo sirve como caso reproducible para estudiar si una edicion selectiva de tensores puede separar la ganancia de una tarea del coste en instrucciones generales, gracias a `recipe.json` y a los hashes de los pesos de entrada y salida.
- Reconstruccion y auditoria de artefactos: al poder regenerarse desde dos modelos publicos en menos de un minuto en CPU, es adecuado para validar pipelines de reproducibilidad y comparar contra merges WiSE-FT con la misma configuracion de muestreo.
- Evaluacion de formatos de respuesta en matematicas: util para medir cuanto de una mejora en GSM8K estricto proviene del formato `\boxed{}` frente a habilidad matematica real, comparando evaluadores estrictos y laxos sobre el mismo modelo.
- Prototipado de asistentes de aritmetica en ingles: para tareas de problemas verbales de primaria donde se requiere una respuesta final delimitada y extraible por expresion regular.
- Linea base en estudios de instrucciones: como referencia de un modelo de 3.200 millones de parametros que conserva IFEval cercano al base mientras mantiene ganancia en GSM8K, para comparar metodos de edicion o de merge.
- Despliegue ligero con transformers: la carga con `AutoModelForCausalLM.from_pretrained` en bfloat16 y `device_map="auto"` permite integrarlo en entornos de investigacion con una sola GPU, usando la misma configuracion de generacion de Meta (temperatura 0.6, top-p 0.9, hasta 4.096 tokens nuevos).
- Analisis de efectos laterales de fine-tunes: util para comprobar, con MMLU-Pro y HumanEval+, si una edicion de pesos introduce regresiones fuera del dominio objetivo.

## Benchmarks y rendimiento

Evaluacion pre-registrada, ejecutada una sola vez sobre items no usados para elegir la edicion: GSM8K test, mitad B (659 problemas, 8 muestras cada uno) y una mitad sellada de IFEval (271 prompts, 16 muestras cada uno). Precision en %, media por item sobre las muestras. Muestreo segun la configuracion de generacion de Meta (temperatura 0.6, top-p 0.9), como maximo 4.096 tokens nuevos. GSM8K estricto califica el ultimo bloque `\boxed{}` de la respuesta; el laxo toma el bloque y, si no existe, el ultimo numero.

| Modelo | GSM8K estricto | GSM8K laxo | IFEval |
|---|---|---|---|
| base (Llama-3.2-3B-Instruct) | 69.3 | 77.9 | 70.1 |
| fine-tune (MergeBench math) | 78.9 | 82.2 | 57.0 |
| WiSE-FT, α = 0.3 | 79.1 | 80.7 | 66.9 |
| WiSE-FT, α = 0.5 | 81.7 | 81.9 | 64.6 |
| receta de control (WiSE-FT 0.5 con bloques 0–11 y MLP de bloques 24–27 en el base) | 80.1 | 81.2 | 68.1 |
| este modelo | 80.7 | 81.3 | 69.3 |

Diferencias de este modelo frente a cada alternativa, en puntos, con intervalos bootstrap pareados al 95 % sobre items:

| Frente a | GSM8K estricto | IFEval |
|---|---|---|
| base | +11.4 (+9.7 … +13.1) | −0.8 (−2.2 … +0.5) |
| WiSE-FT 0.3 | +1.6 (+0.4 … +2.7) | +2.3 (+1.0 … +3.8) |
| WiSE-FT 0.5 | −1.0 (−2.1 … +0.0) | +4.7 (+2.8 … +6.6) |
| receta de control | +0.6 (−0.4 … +1.5) | +1.2 (+0.0 … +2.4) |

Los tres criterios pre-registrados se cumplieron: el modelo conserva la ganancia de GSM8K estricto del fine-tune (proporcion retenida 1.18, intervalo 1.03 … 1.37) y recupera el 94 % de la perdida de IFEval (0.84 … 1.04), frente al 58 % y el 76 % de los merges WiSE-FT simples. Esta por delante de WiSE-FT 0.3 en ambas tareas; frente a WiSE-FT 0.5 cede alrededor de un punto de GSM8K (el intervalo toca cero) a cambio de 4.7 puntos de IFEval. No obtiene la mejor puntuacion individual en ninguna de las dos tareas: WiSE-FT 0.5 es superior en GSM8K y el base es superior en IFEval (no distinguible de este modelo).

En items de desarrollo, con menos muestras y fuera de la evidencia pre-registrada, no se detecto efecto lateral frente al base: MMLU-Pro +0.1 (−2.0 … +2.1) sobre 300 items, HumanEval+ +1.2 (−1.3 … +3.9) sobre 164 problemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de calculo, 3.212.749.824 parametros en bfloat16 equivalen a unos 6,4 GB de pesos, y en cuantizacion de 8 bits a unos 3,2 GB, sin contar cache KV ni activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el repositorio esta etiquetado con `transformers` y `text-generation-inference`, y la model card incluye un ejemplo de carga con `AutoModelForCausalLM.from_pretrained(repo, torch_dtype=torch.bfloat16, device_map="auto")`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La reconstruccion del modelo desde los dos modelos publicos se indica que se completa en menos de un minuto en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K estricto | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| este modelo | 3.212.749.824 | no disponible | 80.7 | 69.3 | llama3.2 | Hugging Face (600 descargas) |
| Llama-3.2-3B-Instruct (base) | 3.212.749.824 | no disponible | 69.3 | 70.1 | llama3.2 | Hugging Face (Meta) |
| MergeBench/Llama-3.2-3B-Instruct_math | no disponible | no disponible | 78.9 | 57.0 | no disponible | Hugging Face |
| WiSE-FT 0.5 sobre base y fine-tune | 3.212.749.824 | no disponible | 81.7 | 64.6 | llama3.2 | derivado, no publicado como repo propio |

Notas de la comparativa: WiSE-FT 0.3 y WiSE-FT 0.5 son configuraciones de merge del mismo par de modelos, no modelos publicados de forma independiente. El autor indica que en una segunda familia (Gemma-2-2b-it y su fine-tune matematico de MergeBench) solo se midieron merges simples sobre items de desarrollo, y que el merge simple ya dejaba poco margen para que una edicion mostrara efecto.

## Limitaciones y advertencias

- No demuestra habilidad matematica: la mayor parte de la ganancia en GSM8K estricto proviene del habito de escribir la respuesta en `\boxed{}`. Con evaluador laxo, el fine-tune esta 4.3 puntos por encima del base en estos items (9.7 en estricto) y este modelo 3.4 (+2.1 … +4.8; 11.4 en estricto).
- No se demuestra que haga falta un LLM para encontrar la edicion: no se ejecuto ningun brazo de busqueda automatica ni otro metodo training-free (por ejemplo DG-Hard). La receta de control, escrita con la misma sonda, queda cerca de este modelo, lo que sugiere que el mapa de sondas aporta la mayor parte del resultado.
- Sin replicacion: un unico resultado final y un unico par de modelos. En la segunda familia solo se midieron merges simples en desarrollo.
- La comparacion es contra merges WiSE-FT simples (Wortsman et al., 2022), no contra "metodos simples" en general.
- Modelos pequenos, prompts propios y muestreo propio; las comparaciones secundarias no estan corregidas por el numero de comparaciones.
- El autor lo declara explicitamente un artefacto de investigacion que documenta un resultado medido, no una mejora de proposito general sobre Llama-3.2-3B-Instruct.
- Idioma: solo ingles. Contexto: no disponible en la informacion proporcionada, heredado del base.
- Licencia llama3.2: existen restricciones de uso comercial y obligaciones de atribucion propias de la licencia de Llama 3.2; deben revisarse antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o alucinacion en la informacion disponible.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GokhanCalkap/Llama-3.2-3B-Instruct-math-fable-repaired
- Fine-tune de partida: https://huggingface.co/MergeBench/Llama-3.2-3B-Instruct_math
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Espejo de pesos base citado: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Referencia metodologica citada en la model card: Wortsman et al., 2022 (WiSE-FT)
