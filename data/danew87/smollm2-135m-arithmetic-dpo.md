# danew87/SmolLM2-135M-Arithmetic-DPO

## Resumen

SmolLM2-135M-Arithmetic-DPO es un ajuste fino mediante DPO (Direct Preference Optimization) del modelo SmolLM2-135M-Instruct de HuggingFaceTB, publicado por el usuario danew87 como ejercicio práctico del curso smol de Hugging Face. El modelo parte de los 134.515.008 parámetros del SmolLM2-135M-Instruct original y aplica un adaptador LoRA de rango 8 sobre las proyecciones query y value, posteriormente fusionado en los pesos base y guardado en FP16.

El objetivo declarado es un experimento de alineamiento de preferencias local y muy acotado: se generaron 96 pares sintéticos de preferencia en inglés centrados en aritmética elemental, donde la respuesta elegida usa multiplicación para grupos de elementos y suma un resto, mientras que la rechazada sustituye la multiplicación por una suma. El entrenamiento se realizó en Apple MPS con 24 actualizaciones AdamW, 4 pares por actualización, beta 0.1 y semilla 51.

Su relevancia es fundamentalmente didáctica y de reproducibilidad: sirve como plantilla mínima para entender el pipeline de DPO con LoRA sobre un modelo pequeño, no como un modelo de producción. El propio autor advierte de que no garantiza precisión aritmética ni mejora del razonamiento general y desaconseja su uso para cálculos financieros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (SmolLM2), ajuste fino con LoRA fusionado |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de SmolLM2-135M-Instruct) |
| Tipos de cuantizacion | No disponible (pesos guardados en FP16; compatible con cuantizacion posterior via llama.cpp/GGUF, no confirmado por el autor) |
| Idiomas soportados | No disponible (los pares de entrenamiento son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct, un transformer decoder-only de tipo Llama con 134,5 millones de parametros. Sobre esa base se aplico un adaptador LoRA de rango 8 en las proyecciones query y value, entrenado con DPO (Direct Preference Optimization) usando los pesos originales con adaptadores desactivados como modelo de referencia. El adaptador se fusiono en el modelo base y se guardo en FP16.

El dataset de entrenamiento es completamente sintetico y muy reducido: 96 pares de preferencia en ingles generados por script, donde la respuesta chosen aplica multiplicacion para grupos de items y suma un resto, y la rejected sustituye la multiplicacion por una suma. El entrenamiento se ejecuto en Apple MPS durante 24 actualizaciones AdamW con 4 pares por actualizacion, beta 0.1 y semilla 51. El autor indica que tanto el codigo de entrenamiento como el de evaluacion se prepararon y ejecutaron con asistencia de IA. No se reporta numero de tokens de entrenamiento ni composicion detallada del dataset mas alla de los 96 pares sinteticos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de SmolLM2-135M-Instruct.
- Razonamiento aritmetico elemental en el dominio muy estrecho del dataset de preferencias (multiplicacion de grupos mas suma de resto).
- Formato conversacional (chat template de SmolLM2-Instruct).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no confirmadas; el entrenamiento DPO es solo en ingles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Reproduccion didactica de un pipeline DPO: el modelo sirve como ejemplo minimo para ejecutar `python train.py` en un directorio limpio y observar como 24 pasos de DPO con LoRA modifican el comportamiento de un modelo de 135M.
- Evaluacion comparativa de alineamiento: permite medir el efecto de DPO sobre GSM8K con generacion greedy zero-shot y limite de 256 tokens, usando `evaluate.py` con el `test.jsonl` oficial de OpenAI GSM8K.
- Prototipado de experimentos de preferencia en hardware de consumo: al ser un modelo de 0,3 GB en FP16 y entrenarse en Apple MPS, es adecuado para validar hiperparametros (beta, rango LoRA, tamano de batch) antes de escalar a modelos mayores.
- Docencia en cursos de alineamiento: ilustra de forma concreta la diferencia entre respuesta chosen y rejected en un dominio aritmetico controlado, con un dataset sintetico de 96 pares facil de inspeccionar.
- Pruebas de integracion con transformers y TGI: el modelo es compatible con text-generation-inference y endpoints, por lo que puede usarse para validar pipelines de despliegue con un checkpoint pequeno.
- Baseline negativo en investigacion de razonamiento aritmetico: al estar entrenado solo con 96 pares sinteticos, sirve como referencia de lo que no debe esperarse de un ajuste DPO de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona un script de evaluacion sobre GSM8K (generacion greedy zero-shot con limite de 256 tokens), pero no reporta cifras de exactitud en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP16 (tamano del repo reportado por el Hub), y del orden de 0,1-0,2 GB si se cuantiza a 4-8 bits.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe en GPUs integradas y en Apple Silicon via MPS. No requiere A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; el autor no documenta despliegue con vLLM, llama.cpp u Ollama, aunque al ser un modelo tipo Llama es plausible su conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (135M) se espera baja latencia en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolLM2-135M-Arithmetic-DPO | 134.515.008 | No disponible | Apache 2.0 | Ajuste DPO con LoRA sobre 96 pares sinteticos; uso didactico |
| SmolLM2-135M-Instruct | 134.515.008 | No disponible | Apache 2.0 | Modelo base; capacidades generales de chat e instrucciones |
| SmolLM2-360M-Instruct | No disponible en esta ficha | No disponible | Apache 2.0 | Version mayor de la familia SmolLM2 con mejor rendimiento general |

El modelo comparado mas directo es su base SmolLM2-135M-Instruct, del que solo se diferencia por el ajuste DPO de 24 pasos sobre 96 pares sinteticos. Frente a SmolLM2-360M-Instruct, el modelo aqui descrito es mas pequeno y especializado en un dominio aritmetico muy estrecho, sin datos publicados que permitan afirmar una mejora general. No se dispone de resultados de benchmarks para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre un dataset sintetico en ingles, puede heredar los sesgos de SmolLM2-135M-Instruct y reforzar patrones aritmeticos muy especificos.
- Riesgo de alucinacion: alto en dominios fuera del entrenamiento; el autor advierte explicitamente de que no garantiza precision aritmetica ni mejora del razonamiento general.
- Limitaciones de contexto o idioma: el entrenamiento DPO es solo en ingles y con 96 pares; no se documenta el contexto maximo del modelo resultante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es adecuado para produccion segun la propia model card.
- Caveat importante: el autor desaconseja su uso para calculos financieros y senala que el ejercicio es demasiado estrecho para garantizar exactitud. No usar como componente critico de sistemas de calculo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/danew87/SmolLM2-135M-Arithmetic-DPO
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct (referenciado en la model card)
- Curso smol de Hugging Face: no se proporciona URL en la informacion disponible
- Paper de DPO: no se proporciona URL en la informacion disponible
- Repositorio de codigo de entrenamiento: no se proporciona URL en la informacion disponible (el autor indica ejecutar `python train.py` y `python evaluate.py`)
