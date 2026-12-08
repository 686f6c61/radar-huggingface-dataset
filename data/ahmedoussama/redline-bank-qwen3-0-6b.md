# ahmedoussama/redline-bank-qwen3-0.6b

## Resumen

Redline Bank es un ajuste fino completo del modelo Qwen3-0.6B (596 millones de parametros) desarrollado por el usuario ahmedoussama, especializado en correccion gramatical, ortografica y de puntuacion de texto bancario y financiero en ingles. A diferencia de un modelo generativo convencional, no reescribe el texto: devuelve una lista JSON de ediciones con el span original, el reemplazo y el numero de ocurrencia, de modo que una interfaz pueda presentarlas como sugerencias revisables. La motivacion principal es preservar el lenguaje de dominio: terminos definidos, cifras, instrumentos financieros y formulaciones legales no deben "corregirse".

El modelo se entrena sobre un corpus de aproximadamente 4,06 millones de frases bancarias limpias (que incluye quejas de consumo del CFPB, 13.337 frases de presentaciones SEC EDGAR y frases semilla escritas a mano) y un mix de correcciones sinteticas generadas mediante nueve funciones de corrupcion. El ajuste se realizo en una unica GPU T4 con Llama Factory, lo que lo convierte en un ejemplo de especializacion de bajo coste sobre un modelo pequeno.

Su relevancia practica esta en el equilibrio entre especializacion y coste: con 0,6B de parametros supera a coedit-large (770M) en texto bancario con un F0.5 de 0,742 frente a 0,379 y reduce drasticamente la tasa de falsos positivos sobre texto ya correcto (14,7% frente a 72,5%). La contrapartida es que en ingles general queda por debajo de coedit-large, por lo que el autor recomienda usar la variante general del mismo proyecto para texto no bancario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con ajuste fino completo |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parametros, y aplica un ajuste fino completo de todos los parametros (no LoRA ni adaptadores) sobre una unica GPU T4. El entrenamiento se realizo con Llama Factory y la salida se formatea como una lista JSON de ediciones con los campos `o` (span original), `c` (reemplazo) y `n` (numero de ocurrencia), devolviendo `[]` cuando el texto ya es correcto.

Los datos de entrenamiento combinan aproximadamente 4,06 millones de frases bancarias limpias procesadas con Spark (quejas de consumo del CFPB, 13.337 frases de presentaciones SEC EDGAR y frases semilla escritas a mano) con un mix de 70.000 correcciones bancarias sinteticas. Estas correcciones se generan inyectando errores mediante nueve funciones de corrupcion sobre las frases reales, lo que explica que el modelo aprenda a detectar y corregir tipos de error concretos (mayusculas, erratas, palabras confundibles, concordancia sujeto-verbo, articulos, puntuacion, plural, tiempo verbal y preposiciones). No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Correccion gramatical, ortografica y de puntuacion en texto bancario y financiero en ingles, devolviendo ediciones estructuradas en JSON en lugar de texto reescrito.
- Preservacion del lenguaje de dominio: no modifica instrumentos, terminos definidos, cifras ni formulaciones legales.
- Deteccion de errores por tipo: mayusculas (recall 0,983), erratas (0,883), palabras confundibles como there/their (0,883), concordancia sujeto-verbo (0,817), articulos (0,750), puntuacion (0,700), plural (0,600), tiempo verbal (0,583) y preposiciones (0,500).
- Salida JSON valida en el 100% de los casos evaluados (valid JSON 1.000).
- Capacidad de abstenerse: devuelve `[]` cuando el texto ya es correcto (tasa de no-op del 14,7% en texto bancario correcto).
- Soporte de plantilla de chat de Qwen3 con `enable_thinking=False` para decodificacion directa sin modo de razonamiento.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Revision de correspondencia bancaria con clientes: el modelo procesa cartas, respuestas a reclamaciones y avisos de cuenta y devuelve sugerencias de edicion que un revisor humano aplica o descarta, evitando reescrituras que alteren el tono o el significado.
- Control de calidad de clausulas de contratos: al no modificar terminos definidos ni formulaciones legales, es adecuado para pasar sobre borradores de clausulas y detectar solo errores de concordancia, articulos o puntuacion.
- Integracion en editores con interfaz de sugerencias: el formato JSON `{o, c, n}` permite mapear cada edicion a un span concreto del documento y mostrarla como sugerencia aceptable o rechazable, con soporte para ocurrencias repetidas mediante el campo `n`.
- Preprocesado en pipelines de documentacion financiera: puede ejecutarse como paso previo a la publicacion de informes o folletos para reducir erratas y errores de concordancia sin tocar cifras ni terminologia tecnica.
- Moderacion y limpieza de tickets de soporte: aplicable a mensajes de clientes o a las respuestas del equipo antes de enviarlas, con bajo riesgo de falsos positivos gracias a su tasa de no-op del 14,7% en texto ya correcto.
- Evaluacion de calidad en herramientas GEC: sirve como referencia especializada para comparar sistemas de correccion en dominio bancario, donde supera a coedit-large en F0.5 (0,742 frente a 0,379) y en exact match (0,455 frente a 0,117).
- Despliegue en infraestructura modesta: con 596M de parametros y un ajuste hecho en una T4, es viable en entornos con GPU de gama media o incluso CPU para lotes pequenos, lo que facilita su uso en equipos de cumplimiento o documentacion.

## Benchmarks y rendimiento

Conjunto de evaluacion bancario (400 frases con errores y 400 correctas, puntuado a nivel de edicion):

| Metrica | coedit-large (770M) | Redline Bank (0.6B) |
|---|---|---|
| Precision | 0.359 | 0.759 |
| Recall | 0.487 | 0.681 |
| F0.5 | 0.379 | 0.742 |
| Exact match (frase totalmente corregida) | 0.117 | 0.455 |
| Tasa de no-op (edita texto ya correcto) | 0.725 | 0.147 |
| JSON valido | no disponible | 1.000 |

Texto de dominio general del mismo conjunto: F0.5 0.475 frente a 0.357 de coedit-large, con tasa de no-op de 0.297 frente a 0.647.

Segundo conjunto bancario, construido de forma independiente en el cuaderno de reevaluacion: F0.5 0.775 frente a 0.409, exact match 0.542 frente a 0.125 y tasa de no-op de 0.188 frente a 0.720.

Recall por tipo de error (conjunto bancario, 60 frases por tipo):

| Tipo de error | Recall | Exact |
|---|---|---|
| Mayusculas | 0.983 | 0.683 |
| Errata | 0.883 | 0.767 |
| Palabra confundible | 0.883 | 0.667 |
| Concordancia sujeto-verbo | 0.817 | 0.550 |
| Articulo | 0.750 | 0.550 |
| Puntuacion | 0.700 | 0.517 |
| Plural | 0.600 | 0.417 |
| Tiempo verbal | 0.583 | 0.383 |
| Preposicion | 0.500 | 0.367 |

JFLEG test (747 frases de aprendices, 4 correcciones humanas por frase, GLEU; mayor es mejor):

| Sistema | GLEU |
|---|---|
| Texto fuente sin ediciones | 40.21 |
| Redline Bank | 51.26 |
| coedit-large | 55.63 |
| Redline (general) | 59.02 |
| Referencia humana | 61.12 |

Advertencia del autor: los errores del conjunto bancario son sinteticos, inyectados con las mismas funciones de corrupcion usadas en el entrenamiento, por lo que no constituyen un benchmark publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits el requisito baja por debajo de 1 GB para los pesos.
- GPU recomendadas: el ajuste se realizo en una unica T4, por lo que cualquier GPU con al menos 4-8 GB de VRAM es suficiente; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el repo); llama.cpp, Ollama o vLLM no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card recomienda `do_sample=False` y `max_new_tokens=160` para la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F0.5 (bancario) | Tasa no-op (bancario) | GLEU (JFLEG) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Redline Bank | 596M | no disponible | 0.742 | 0.147 | 51.26 | cc-by-nc-4.0 | Hugging Face |
| coedit-large | 770M | no disponible | 0.379 | 0.725 | 55.63 | no disponible en la informacion | Hugging Face |
| Redline (general) | 596M | no disponible | no disponible | no disponible | 59.02 | no disponible en la informacion | Hugging Face |

En texto bancario, Redline Bank duplica aproximadamente la precision de coedit-large en F0.5 y reduce la tasa de no-op en un factor de cinco. En ingles general de aprendices (JFLEG), en cambio, queda por debajo de coedit-large y de la variante general Redline, lo que refleja el coste de la especializacion.

## Limitaciones y advertencias

- Especializacion estrecha: rinde peor que coedit-large y que Redline general en texto no bancario; el autor recomienda explicitamente usar la variante general para ingles fuera de dominio financiero.
- Evaluacion con errores sinteticos: los resultados del conjunto bancario proceden de errores inyectados con las mismas funciones de corrupcion del entrenamiento, por lo que pueden sobreestimar el rendimiento en errores humanos reales.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay soporte documentado de otros idiomas.
- Licencia cc-by-nc-4.0: prohibe el uso comercial; cualquier despliegue en produccion dentro de una entidad financiera requeriria una licencia alternativa no documentada.
- Riesgo de alucinacion: aunque la salida es JSON estructurado, el modelo podria proponer ediciones incorrectas o spans que no resuelven; el codigo de ejemplo incluye una funcion `apply_edits` que omite las ediciones no resolubles, lo que sugiere que el caso ocurre.
- Ambiguedad en ocurrencias repetidas: el campo `n` desambigua que ocurrencia de `o` se corrige, pero textos con muchas repeticiones pueden requerir validacion adicional.
- Sin datos publicados sobre sesgos: no se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Modelo de 0,6B: la capacidad de razonamiento general es limitada; debe tratarse como un corrector especializado y no como un asistente conversacional general.
- Fecha de creacion futura (2026-11-20) en los metadatos del repo, lo que puede indicar metadatos inconsistentes; conviene verificar antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedoussama/redline-bank-qwen3-0.6b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante general Redline: https://huggingface.co/ahmedoussama/redline-qwen3-0.6b
- Cuaderno de reevaluacion en Kaggle: https://www.kaggle.com/code/ososovic/qwen3-bank-grammar-reeval
- Dataset CoEdit (Grammarly): https://huggingface.co/datasets/grammarly/coedit
- Dataset W&I+LOCNESS detokenizado: https://huggingface.co/datasets/512duncanl/wi_locness_detokenized
- Dataset C4 200M cleaned 365k: https://huggingface.co/datasets/512duncanl/c4_200m_cleaned_365k
