# kaopanboonyuen/KaoOCR-General-1.0a

## Resumen

KaoOCR-General-1.0a es un motor de OCR (reconocimiento óptico de caracteres) para tailandés e inglés desarrollado por GSB AI Lab, el laboratorio de inteligencia artificial del Government Savings Bank (banco estatal de ahorros de Tailandia). Se distribuye como un pipeline completo que detecta líneas de texto en una página, recorta cada línea y la transcribe con un reconocedor CTC de aproximadamente 0,6 millones de parámetros, devolviendo el texto en orden de lectura. Su rasgo diferencial es que está diseñado para ejecutarse íntegramente en CPU mediante ONNX Runtime, sin GPU ni pila de serving.

El modelo se publica como versión alfa (1.0a) y forma parte de la familia KaoOCR, que incluye otras variantes como KaoOCR-Ledger, orientada a la extracción de tablas y Markdown. La variante General es exclusivamente OCR: no genera Markdown ni interpreta estructura de tablas. El reconocedor se ha ajustado con fine-tuning CTC sobre dos corpus públicos de escritura manual tailandesa, con una mezcla de reinyección de texto impreso sintético para evitar regresiones en documentos impresos.

La relevancia del modelo reside en su perfil de despliegue: un checkpoint mínimo, licencia Apache 2.0 y ejecución en CPU lo hacen adecuado para entornos con recursos limitados o requisitos de privacidad que impiden enviar documentos a servicios en la nube. No obstante, sus métricas de reconocimiento de escritura manual siguen siendo bajas (CER de 0,80 en validación), por lo que debe evaluarse cuidadosamente antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector de líneas + reconocedor CTC (line recogniser) exportado a ONNX |
| Parámetros totales | ~0,6 M (reconocedor de líneas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de hasta 1600 px de ancho y 48 px de alto por línea |
| Tipos de cuantización | No disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`rec.onnx`) y PyTorch (`pytorch/rec_weights.pt`) |

## Arquitectura y entrenamiento

El sistema es un pipeline en cascada: un detector de texto localiza las líneas de la página, cada recorte se pasa a un reconocedor CTC que produce la transcripción, y finalmente se reordena la salida según el orden de lectura. El reconocedor es un modelo pequeño (~0,6 M de parámetros) con 530 clases de salida, ejecutado con ONNX Runtime y el proveedor `CPUExecutionProvider`. El pipeline gestiona orientación, corrección de inclinación (deskew) y orden de lectura, y puede devolver texto plano o JSON con líneas y cajas delimitadoras.

El entrenamiento consistió en un fine-tuning CTC ligero únicamente del reconocedor, sobre dos corpus públicos de líneas manuscritas en tailandés, divididos por hash MD5 de la frase normalizada (2 % validación, 3 % test). En cada batch se reinyectó aproximadamente un 25 % de texto tailandés impreso renderizado para preservar el rendimiento en documentos impresos. Se aplicó una mezcla WiSE-FT con α barrido en {0,3; 0,5; 0,7; 1,0}, seleccionándose α = 1,00. Hiperparámetros destacados: optimizador AdamW (β = 0,9/0,98, weight decay 0,01), LR pico 1e-4 con 100 pasos de warm-up y decaimiento coseno hasta un suelo del 2 %, batch 64, grad clip 5,0, hasta 5 épocas con early stopping de paciencia 3, precisión bf16 y semilla 42. La exportación ONNX se verificó contra PyTorch con una diferencia máxima de 1,2e-05.

## Capacidades

- Reconocimiento de texto en imágenes de páginas escaneadas o fotografías, en tailandés e inglés.
- Detección automática de líneas de texto y devolución en orden de lectura.
- Manejo de orientación y corrección de inclinación de la página.
- Reconocimiento de escritura manual en tailandés (objetivo principal del ajuste).
- Salida en texto plano o en JSON estructurado con líneas y cajas delimitadoras.
- Ejecución en CPU sin GPU ni pila de serving.
- Procesamiento por lotes: múltiples procesos con un hilo cada uno superan a un solo proceso con varios hilos.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de Markdown o tablas (para ello existe KaoOCR-Ledger).

## Casos de uso

- Digitalización de formularios bancarios manuscritos en tailandés: el modelo puede leer líneas de texto de documentos escaneados en entornos sin GPU, lo que encaja con la naturaleza del banco que lo desarrolla y con requisitos de privacidad de datos financieros.
- Extracción de texto en aplicaciones de escritorio o móviles con CPU: al ejecutarse con ONNX Runtime y ~0,6 M de parámetros, puede integrarse en clientes ligeros sin infraestructura de servidor.
- Procesamiento por lotes de archivos escaneados: el script de inferencia acepta carpetas completas y genera un `.txt` por página, útil para digitalizar archivos históricos.
- Preprocesamiento para pipelines de NLP: la salida JSON con líneas y cajas permite alimentar sistemas posteriores de búsqueda o indexación de documentos tailandeses.
- Verificación de documentos en kioscos o terminales de autoservicio: la ejecución exclusiva en CPU y el tamaño reducido permiten desplegarlo en hardware de bajo coste.
- Anotación asistida de corpus: la salida estructurada en JSON puede servir como borrador para revisión humana en proyectos de etiquetado de texto tailandés.

## Benchmarks y rendimiento

Resultados publicados por el autor en ThaiOCRBench (escala 0-100, mayor es mejor; NLS = 1 − distancia de edición normalizada). Los datos provienen de una ejecución propia del autor, no de un leaderboard oficial.

| Modelo | OCR (NLS) | vs referencia |
|---|---:|---:|
| KaoOCR-General-1.0c | 39,8 | +2,5 |
| KaoOCR-General-1.0a | 39,2 | +1,9 |
| KaoOCR-General-1.0b | 38,8 | +1,5 |
| OpenThai2.1-OCR-Text (referencia) | 37,3 | n/a |

Validación retenida del reconocedor (solo reconocedor, CTC greedy; CER, menor es mejor):

| CER | Antes | Después | Relativo |
|---|---:|---:|---:|
| Líneas manuscritas | 0,9200 | 0,8036 | −12,7 % |
| Líneas impresas (sintéticas) | 0,0436 | 0,0290 | −33,5 % |

El propio autor advierte que un CER de 0,80 indica que la escritura manual está lejos de resolverse, y que la cifra de texto impreso corresponde a líneas renderizadas, por lo que debe interpretarse como ausencia de regresión.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU mediante ONNX Runtime.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier CPU de consumo; el tamaño del repositorio es de 0,0 GB según Hugging Face y el reconocedor tiene ~0,6 M de parámetros.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider`; el repositorio incluye `inference.py` y el módulo `runtime.line_engine.LineOCR`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. El autor recomienda, para trabajos por lotes, usar N procesos con 1 hilo cada uno en lugar de 1 proceso con N hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | OCR (NLS) en ThaiOCRBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KaoOCR-General-1.0a | ~0,6 M (reconocedor) | Línea de hasta 1600×48 px | 39,2 | Apache 2.0 | Hugging Face |
| KaoOCR-General-1.0c | ~0,6 M (reconocedor) | Línea de hasta 1600×48 px | 39,8 | Apache 2.0 | Hugging Face |
| OpenThai2.1-OCR-Text | No disponible | No disponible | 37,3 | No disponible | Referencia del benchmark |
| KaoOCR-Ledger-1.0a | No disponible | No disponible | No disponible (orientado a Markdown/tablas) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Versión alfa (1.0a): el propio autor la califica como experimental de laboratorio; no debe asumirse estabilidad de API ni de resultados.
- Reconocimiento de escritura manual todavía deficiente: CER de 0,8036 en validación, es decir, aproximadamente un 80 % de error a nivel de carácter en líneas manuscritas.
- Solo OCR: no genera Markdown ni interpreta tablas; para esos casos el autor remite a KaoOCR-Ledger.
- Idiomas limitados a tailandés e inglés; no se documenta soporte de otros idiomas.
- Los benchmarks proceden de una ejecución propia del autor con sus propios scorers, no de un leaderboard oficial; los deltas pueden diferir en 0,1 por redondeo.
- Riesgo de alucinación y errores de transcripción inherente a los modelos CTC, especialmente en manuscritos y documentos de baja calidad.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera de los corpus de validación.
- Licencia Apache 2.0: permite uso comercial, pero al ser una versión alfa conviene validar el rendimiento en los documentos propios antes de desplegarla en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaopanboonyuen/KaoOCR-General-1.0a
- KaoOCR-Ledger-1.0a (variante para Markdown y tablas): https://huggingface.co/kaopanboonyuen/KaoOCR-Ledger-1.0a
- Perfil del autor en Hugging Face: https://huggingface.co/kaopanboonyuen
