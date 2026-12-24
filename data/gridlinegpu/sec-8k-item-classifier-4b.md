# gridlinegpu/sec-8k-item-classifier-4b

## Resumen

El modelo `gridlinegpu/sec-8k-item-classifier-4b` es un adaptador LoRA de PEFT para el modelo base Qwen3.5-4B, entrenado por Gridline para clasificar formularios SEC EDGAR Form 8-K y devolver un objeto JSON con la lista completa de códigos de item aplicables. No es un modelo de pesos fusionados: debe cargarse sobre Qwen3.5-4B.

Resuelve una tarea de extracción estructurada y multietiqueta sobre documentos regulatorios financieros en inglés, cubriendo 21 códigos de item concretos (1.01 a 8.01). El modelo base sin entrenar obtiene solo un 6,4 % de acierto exacto de la lista completa; tras el entrenamiento LoRA alcanza un 80,6 % de acierto exacto de la lista completa en 1.000 presentaciones de prueba posteriores a las de entrenamiento, con un 88,26 % de Micro-F1 y 100 % de JSON válido.

Es relevante por su coste de entrenamiento (1,47 dólares en dos rondas supervisadas sobre 5.840 filas) y porque demuestra que un adaptador LoRA de 4B puede igualar a una versión fine-tuned de 9B en la tarea, con una ventana de contexto base de Qwen3.5-4B. El modelo tiene 0 descargas y 0 likes en el momento de la consulta (creado el 24 de diciembre de 2026) y el tamaño del repositorio aparece como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer decoder-only Qwen3.5-4B |
| Parametros totales | 4B (modelo base Qwen3.5-4B); rango LoRA no especificado, el ejemplo de vLLM usa `--max-lora-rank 16` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente en la ficha; los textos de entrenamiento se recortaron a ~2.300 tokens y 62 de 1.000 presentaciones de prueba se truncaron por longitud |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (la misma que Qwen3.5-4B) |
| Formato de pesos | Safetensors con configuración PEFT/LoRA (no requiere fusionado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3.5-4B (base Apache 2.0, referencia `Qwen/Qwen3.5-4B` revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). La tarea es de clasificación multietiqueta estructurada: dado el texto limpio de un Form 8-K, el modelo devuelve exclusivamente un objeto JSON con el campo `items`, por ejemplo `{"items":["2.02","7.01"]}`. Los 21 códigos cubiertos son 1.01, 1.02, 1.03, 1.05, 2.01, 2.02, 2.03, 2.04, 2.05, 2.06, 3.01, 3.02, 3.03, 4.01, 4.02, 5.01, 5.02, 5.03, 5.07, 7.01 y 8.01.

El entrenamiento se realizó en dos rondas supervisadas sobre presentaciones públicas de SEC EDGAR: la ronda uno usó 4.000 presentaciones de enero a agosto de 2026 y la ronda dos añadió 1.840 filas extraídas de las mismas presentaciones. El preprocesado eliminó portada, encabezados de item, casillas y páginas de firma, y truncó los textos a aproximadamente 2.300 tokens. Las etiquetas son los items declarados por la propia empresa, sin modificaciones. La validación se hizo sobre 400 presentaciones de septiembre de 2026 y el test sobre 1.000 presentaciones de octubre y noviembre de 2026, todas posteriores a las de entrenamiento. No se documenta uso de RLHF ni DPO; el método es supervisión directa.

## Capacidades

- Clasificación multietiqueta de Form 8-K: devuelve todos los códigos de item aplicables, no solo uno.
- Salida estrictamente estructurada: produce JSON con la clave `items`; el autor reporta 100 % de JSON válido en el test de 1.000 presentaciones.
- Cobertura de 21 códigos de item definidos (1.01 a 8.01).
- Clasificación de documentos largos: entrenado con textos truncados a ~2.300 tokens; el 62 % de los documentos de test largos se recortaron por longitud y el modelo aun así rindió.
- Generalización a empresas no vistas: 386/480 aciertos en compañías fuera del entrenamiento frente a 420/520 en compañías vistas, según el autor.
- Modo determinista: la model card indica usar temperatura 0 y thinking desactivado (`enable_thinking=False`, etiquetas think desactivadas).
- Soporte multilingüe: no disponible; solo inglés.
- Tool calling, función de agente, visión, audio o razonamiento de múltiples pasos: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación automatizada de registros 8-K en un pipeline EDGAR: el modelo lee el texto limpio de cada formulario y devuelve el JSON de items, permitiendo indexar y separar presentaciones en una base de datos regulatoria sin intervención humana.
- Detección de eventos materiales para alertas de mercado: filtrar automáticamente 8-K que contengan ítems como 2.02 (resultados), 1.01 (acuerdos materiales) o 5.02 (cambios de directivos) y encaminarlos a un sistema de notificación o revisión humana.
- Enrutamiento por área de cumplimiento: usar los códigos de item como señal para enviar cada presentación al equipo legal, financiero o de gobierno corporativo correspondiente.
- Extracción de características para modelos financieros: alimentar datasets de clasificación posterior (riesgo, eventos, cambios societarios) con las etiquetas 8-K generadas automáticamente, reduciendo el coste de etiquetado manual.
- Construcción de benchmarks internos o datasets etiquetados: usar la salida del modelo como etiquetado débil sobre grandes volúmenes de presentaciones y después validar una muestra humana.
- Monitorización de emisores: rastrear los 8-K de una lista de compañías para detectar cambios relevantes (dimisión de directores 5.02, reestructuraciones 2.05, cumplimiento 4.02) y activar alertas por emisor.
- Preprocesado en sistemas RAG sobre filings: enriquecer cada documento con los códigos de item como metadatos para recuperación filtrada, mejorando la precisión de consultas regulatorias.
- Integración en flujos multi-etiqueta de análisis de riesgo: combinar la etiqueta 8-K con otros modelos para clasificar eventos de crédito o procedimientos legales.

## Benchmarks y rendimiento

Test de 1.000 presentaciones de octubre y noviembre de 2026 (posteriores al entrenamiento). El acierto de lista completa exige coincidencia exacta de todos los items declarados.

| Modelo | Lista completa correcta | Intervalo 95 % | Micro-F1 | Macro-F1 | F1 en items raros | JSON valido |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo (4B) | 80,6 % (806/1.000) | 78,0 a 82,9 | 88,26 % | 73,51 % | 78,68 % | 100 % |
| Qwen3.5-9B fine-tuned | 80,3 % (803/1.000) | 77,7 a 82,6 | 88,34 % | 73,88 % | 78,43 % | 100 % |
| Qwen3.5-4B sin entrenar | 6,4 % (64/1.000) | 5,0 a 8,1 | 14,89 % | 10,04 % | 11,60 % | 100 % |
| Claude Sonnet 5.5, solo instrucciones | 67,2 % (672/1.000) | 64,2 a 70,0 | 84,01 % | 77,61 % | 82,62 % | 98,4 % |

Intervalos del 95 % para este modelo: Micro-F1 86,63 a 89,75 y Macro-F1 62,88 a 76,55. F1 en items raros es la media simple sobre 1.02, 2.01, 2.03, 3.01, 3.02, 3.03, 5.01, 5.03 y 5.07. Claude Sonnet 5.5 supera a este modelo en Macro-F1 y en items raros, por ejemplo 85,71 frente a 50,00 en 5.01 y 81,63 frente a 73,91 en 1.02; se le dieron instrucciones sin ejemplos.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada. Con 4B parámetros y bfloat16 el modelo base pondera en el orden de 8 GB de pesos, pero no hay dato oficial.
- GPUs recomendadas: no disponible; el autor no publica GPU de referencia ni pruebas de rendimiento en hardware concreto.
- Cabe en GPUs de consumo: previsiblemente sí en tarjetas con 16 GB o más a bfloat16; el adaptador LoRA es ligero, pero no hay confirmación publicada.
- Opciones de despliegue: vLLM (ejemplo oficial con `--language-model-only --enable-lora --max-lora-rank 16 --lora-modules sec-8k=gridlinegpu/sec-8k-item-classifier-4b`), transformers + peft (código de ejemplo publicado), y potencialmente llama.cpp/Ollama, aunque no se documentan en la ficha.
- Latencia y throughput: no disponibles.
- Recursos de entrenamiento: 1,47 dólares totales en dos rondas supervisadas según el autor (no especifica hardware).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Lista completa 8-K | Micro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sec-8k-item-classifier-4b | 4B base + LoRA | No disponible | 80,6 % | 88,26 % | Apache 2.0 | Hugging Face, PEFT |
| sec-8k-item-classifier-9b | 9B base + LoRA | No disponible | 80,3 % | 88,34 % | Apache 2.0 | Hugging Face, PEFT |
| Qwen3.5-4B sin entrenar | 4B | No disponible | 6,4 % | 14,89 % | Apache 2.0 | Hugging Face |
| Claude Sonnet 5.5 (solo instrucciones) | No disponible | No disponible | 67,2 % | 84,01 % | Comercial | API del proveedor |

El autor indica que la versión de 4B y la de 9B son equivalentes en el test y que recomienda empezar por la de 4B por coste. Claude Sonnet 5.5 obtiene mejor Macro-F1 y mejor rendimiento en items raros, pero peor acierto de lista completa y menor fiabilidad de JSON (98,4 %).

## Limitaciones y advertencias

- Sesgo y cobertura: entrenado únicamente con presentaciones en inglés de 2026; no se ha evaluado su comportamiento en años anteriores ni en otros idiomas.
- Riesgo de error en items raros: F1 de 50,00 en el item 5.01 (8 documentos de test) y de 33,33 en el item 2.04 (3 documentos de test).
- Sin datos fiables para algunos items: ningún documento de test incluía 1.05 ni 2.05, y solo uno cada uno cubrió 1.03 y 2.06.
- Truncado de documentos largos: 62 de las 1.000 presentaciones de test se recortaron por longitud y pueden perder contenido relevante; el entrenamiento se hizo con textos de ~2.300 tokens.
- Confusión entre items solapados: los autores señalan que 7.01 y 8.01 se solapan y que muchos errores se producen entre ellos.
- Alcance limitado: solo devuelve códigos de item; no resume, no extrae importes ni personas, y no presta asesoramiento legal ni de inversión.
- Riesgo de alucinación: no se documenta una métrica específica, pero el modelo puede devolver códigos de item plausibles que no estén en la presentación; el 100 % de JSON válido no garantiza corrección semántica.
- Aviso legal: no está respaldado por la U.S. Securities and Exchange Commission.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta; el tamaño reportado es 0.0 GB, lo que sugiere que los ficheros de pesos pueden no estar subidos o no se han registrado correctamente, y el autor advierte que no ha reejecutado los fragmentos de código contra los archivos publicados.
- Dependencia del modelo base: requiere cargar Qwen3.5-4B junto con el adaptador; las revisiones concretas del base importan (revisión indicada en la model card) y el rango LoRA máximo de vLLM se fija en 16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gridlinegpu/sec-8k-item-classifier-4b
- Versión de 9B: https://huggingface.co/gridlinegpu/sec-8k-item-classifier-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmark, código de scoring y respuestas de test: https://github.com/GridlineGPU/sec-8k-benchmark
- Web del autor: https://gridlinegpu.com
