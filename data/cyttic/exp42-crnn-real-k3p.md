# cyttic/exp42-crnn-real-k3p

## Resumen

`exp42-crnn-real-k3p` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, publicado por el usuario `cyttic` en Hugging Face. El nombre del repositorio indica que forma parte de una serie de experimentos ("Pinkas pilot, exp42", run `crnn_real_k3_s42`) orientados a leer texto de manuscritos del dataset Pinkas.

Se trata de un fine-tuning desde cero con semilla 42 sobre 83 líneas reales de 3 páginas del dataset Pinkas, un conjunto de documentos manuscritos históricos publicado en Zenodo en 2019 (Rabaev, Kurar Barakat y El-Sana, licencia CC-BY-4.0). El modelo cuenta con aproximadamente 5,33 millones de parámetros y se distribuye en formato `safetensors`.

Su relevancia es acotada pero clara: documenta un experimento reproducible de OCR de manuscritos históricos con métricas publicadas (CER 0,4184 y WER 0,9271 en el conjunto de desarrollo), lo que lo convierte en una referencia útil para investigar el comportamiento de arquitecturas CRNN+CTC en escenarios de datos escasos y dominio manuscrito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR de imagen a secuencia, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de CRNN para reconocimiento de texto en imágenes: una etapa convolucional que extrae características visuales de la imagen de la línea, seguida de una capa recurrente que modela la secuencia y una cabeza de salida entrenada con pérdida CTC para alinear la predicción con la transcripción sin necesidad de segmentación por carácter.

Según la model card, el entrenamiento consiste en un fine-tuning desde cero (semilla 42) sobre 83 líneas reales procedentes de 3 páginas del dataset Pinkas. El conjunto de desarrollo empleado para evaluar consta de 3 páginas (108 líneas), con imágenes preprocesadas mediante estiramiento de contraste y decodificación greedy. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de refuerzo o alineamiento posteriores (RLHF/DPO no aplican en un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes procedentes del dominio Pinkas (documentos históricos).
- Inferencia imagen a secuencia mediante decodificación CTC greedy.
- Trabajo con imágenes preprocesadas con estiramiento de contraste.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe explícita ni modo de pensamiento (*thinking*).
- No se ha documentado capacidad de visión más allá del propio OCR de línea.

## Casos de uso

- Digitalización de manuscritos históricos del dominio Pinkas: el modelo puede procesar líneas recortadas de páginas escaneadas y devolver transcripciones, aprovechando que fue entrenado específicamente sobre 83 líneas reales de ese corpus.
- Investigación en OCR de datos escasos: sirve como línea base reproducible (semilla 42, métricas publicadas) para comparar arquitecturas CRNN+CTC cuando solo se dispone de decenas de líneas etiquetadas.
- Evaluación de preprocesado de imagen: el uso de estiramiento de contraste en el conjunto de desarrollo permite estudiar el impacto de técnicas de mejora de imagen en la tasa de error de carácter.
- Prototipado de pipelines de transcripción documental: puede integrarse como módulo OCR en un flujo que recorte líneas, aplique contraste y encole las salidas para revisión humana.
- Análisis de errores en reconocimiento de escritura histórica: los ficheros `dev_predictions.tsv` y `results.json` adjuntos permiten estudiar patrones de confusión a nivel de carácter y palabra.
- Reproducción académica de experimentos: el repositorio incluye log de entrenamiento, predicciones de desarrollo y resultados, lo que facilita replicar o extender el experimento en un entorno de investigación.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al conjunto de desarrollo del propio experimento (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,4184 |
| WER (Word Error Rate) | 0,9271 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es un OCR de dominio específico y no un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros en `safetensors` la huella de pesos es de aproximadamente 21 MB en fp32 (y menos en fp16/bf16), por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con unos pocos cientos de MB de VRAM libre es suficiente, incluidas GTX/RTX de gama baja.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a CRNN+CTC de OCR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido (83 líneas reales de 3 páginas), lo que limita la generalización fuera del dominio Pinkas.
- Las métricas de desarrollo son altas en error (CER 0,4184; WER 0,9271), lo que indica que la calidad de transcripción es baja y requiere revisión humana en cualquier uso real.
- El rendimiento publicado corresponde a un preprocesado concreto (estiramiento de contraste) y decodificación greedy; otros preprocesados o decodificadores pueden alterar los resultados.
- La licencia CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige atribución y compartir bajo la misma licencia las obras derivadas.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; al ser un OCR, el riesgo principal es la transcripción errónea de caracteres y palabras.
- No se especifican requisitos de hardware ni herramientas de despliegue, por lo que la integración en producción requiere trabajo adicional.
- El dataset Pinkas subyacente tiene licencia CC-BY-4.0, pero el modelo derivado se distribuye bajo CC-BY-NC-SA-4.0, con las restricciones que ello implica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k3p
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): no se proporciona URL directa en la información disponible.
