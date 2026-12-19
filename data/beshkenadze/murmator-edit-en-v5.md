# beshkenadze/Murmator-Edit-EN-v5

## Resumen

Murmator Edit EN v5 es un modelo de clasificación de tokens (token-classification) desarrollado por el usuario beshkenadze, diseñado como editor de transcripciones para dictado en inglés. Se construye sobre el encoder ELECTRA Small de Google (google/electra-small-discriminator) y resuelve un problema concreto: limpiar transcripciones de voz eliminando vacilaciones, falsos arranques y corrigiendo nombres técnicos mediante un diccionario externo. El modelo combina un clasificador KEEP/DELETE por token con una cabeza lineal contextual que estima si el contexto suena técnico, permitiendo sustituciones condicionales de alias.

Con 13,48 millones de parámetros y una ventana de 192 tokens, está pensado para ejecutarse en local tras el reconocimiento de voz, con soporte tanto en PyTorch/Transformers como en Core ML para macOS e iOS. Su relevancia radica en el enfoque "on-device": procesa texto localmente sin depender de la nube, con licencia Apache 2.0 y un tamaño lo bastante reducido para caber en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA Small (encoder transformer discriminador) con cabeza de clasificación KEEP/DELETE y cabeza lineal contextual (term_gate) |
| Parametros totales | 13.483.522 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens (WordPiece sin mayúsculas, hasta 190 piezas + CLS y SEP) |
| Tipos de cuantizacion | FP16 (modelo principal), FP32 (cabeza contextual), paletas agrupadas con quantization-aware training en el paquete Core ML |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, term_gate.safetensors), Core ML (JointEdit.mlpackage) |

## Arquitectura y entrenamiento

El modelo parte del encoder ELECTRA Small de Google (versión fa8239aadc095e9164941d05878b98afe9b953c3). Un único encoder produce logits de borrado (KEEP/DELETE) y una puntuación contextual por token. El emparejador de diccionario identifica alias literales y proporciona la grafía a insertar; ambas ediciones usan coordenadas sobre el texto original. La cabeza lineal de 513 parámetros estima si el contexto suena técnico, pero no ve audio ni compara posibles nombres objetivo.

En cuanto al entrenamiento, las versiones anteriores de Murmator Edit usaron texto sintético en inglés y pares de transcripciones del split de entrenamiento de DisfluencySpeech, de Wang y Herremans (arXiv:2406.08820), cuyos autores describen la procedencia Switchboard de esas transcripciones. La v4 se entrenó con dos épocas sobre 32.768 ejemplos con entrenamiento consciente de paletas. La v5 congela el modelo v4 y entrena un clasificador lineal sobre 2.304 ejemplos sintéticos que cubren 48 alias en 24 contextos de software y 24 contextos literales. No se incluyen grabaciones privadas ni registros de entrenamiento.

## Capacidades

- Eliminación de vacilaciones y falsos arranques en transcripciones de dictado (clasificación KEEP/DELETE por token).
- Sugerencia y corrección de nombres técnicos a partir de un diccionario externo proporcionado por el usuario (por ejemplo, "swift ui" a "SwiftUI", "x code" a "Xcode").
- Estimación contextual de si un fragmento suena técnico mediante la cabeza lineal term_gate, que condiciona las sustituciones.
- Procesamiento local on-device, sin dependencia de servicios en la nube.
- Soporte de inferencia en PyTorch/Transformers y en Core ML para macOS 15+ e iOS.
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es exclusivamente un editor de texto para inglés.

## Casos de uso

- Limpieza de dictado en aplicaciones de notas: el modelo elimina vacilaciones ("um", "uh") y falsos arranques antes de insertar el texto final, con revisión previa de las ediciones sugeridas.
- Corrección de terminología técnica en transcripciones de desarrollo: con un diccionario de alias como "swift ui" o "x code", restaura grafías correctas en transcripciones de reuniones o mensajes de voz.
- Integración en asistentes de voz en macOS e iOS: el paquete Core ML (JointEdit.mlpackage) permite ejecutar la edición tras el reconocimiento de voz sin salir del dispositivo.
- Procesamiento por lotes de transcripciones en pipelines de Python: el script edit.py permite pasar transcripciones por stdin y reutilizar una instancia del editor para múltiples enunciados independientes.
- Edición de comandos y código dictados: el modelo puede corregir nombres de herramientas y frameworks, aunque el autor advierte de revisar las ediciones antes de insertarlas en código o comandos.
- Filtrado previo a la publicación de transcripciones: reduce el ruido verbal en actas o subtítulos generados por ASR, con controles sobre números y referencias incluidos en los ejemplos del autor.

## Benchmarks y rendimiento

El autor publica una evaluación en Omni Bench English Quick (solo borrado, 12 enunciados fijos, PyTorch): el modelo mejoró 3 y empeoró 0 en recuento de errores de palabra, con WER del 8,47 %, precisión de borrado del 100 % y recall del 37,5 %. Todos los tramos marcados sobrevivieron. Esta prueba no evalúa la cabeza de términos.

Un experimento local con 100 frases técnicas (50 con corrección requerida y 50 controles limpios) arrojó:

| Método | Frases exactas / 100 | Frases limpias modificadas / 50 | Nombres objetivo restaurados / 51 |
|---|---:|---:|---:|
| Sin editar | 50 | 0 | 0 |
| Borrado + diccionario incondicional | 59 | 39 | 51 |
| Joint v5, umbral 0,90 | 86 | 1 | 40 |
| Dos pasadas contextuales | 86 | 1 | 39 |

Con un diccionario pequeño de cinco entradas, la sustitución incondicional tras borrado logró 58 frases exactas y el método contextual 55. El autor indica que estos resultados técnicos son evidencia de desarrollo y no predicen la precisión en dictado cotidiano. En un conjunto sintético anterior de 120 casos en inglés, la v5 preservó las salidas de la v4, incluido un borrado erróneo.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; 13,48 millones de parámetros en FP16 ocupan aproximadamente 27 MB de pesos, más las activaciones para secuencias de 192 tokens.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada.
- Cabe en GPU consumer y en dispositivos Apple con Core ML (macOS 15+ e iOS con el importador v5).
- Opciones de despliegue: Python 3.12 con uv y Transformers (script edit.py), Swift con Core ML (Text.swift y main.swift), y el paquete JointEdit.mlpackage de 7.164.390 bytes antes del tokenizador externo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de benchmarks comparativos con modelos similares en la información proporcionada. Como referencia estructural, el modelo base google/electra-small-discriminator comparte arquitectura y tamaño (unos 14 millones de parámetros), pero no está especializado en edición de dictado; Murmator Edit EN v5 añade las cabezas de borrado y contexto técnico sobre ese encoder. No se han identificado alternativas directas de edición de disfluencias on-device con datos públicos en la información disponible.

## Limitaciones y advertencias

- El modelo puede cambiar palabras ordinarias cuando su contexto parece técnico; el autor recomienda revisar las ediciones antes de insertarlas, especialmente en código, comandos y mensajes.
- Las puntuaciones están sin calibrar; el umbral de borrado de 0,90 y el sigmoide de términos son valores de desarrollo.
- Los ejemplos del diccionario incluyen entradas deliberadamente ambiguas ("go", "format") como prueba de estrés; el autor recomienda empezar con pocos términos específicos.
- Solo soporta inglés y ventanas de 192 tokens; las transcripciones más largas deben procesarse por ventanas que empiecen en límite de palabra.
- El paquete Core ML es para hosts v5 y es incompatible con el importador de iOS v4.
- La cabeza de términos no ve audio ni compara nombres objetivo; los filtros de tramo y comprobaciones sobre números y referencias no garantizan la preservación del significado.
- Los resultados de benchmarks son evidencia de desarrollo con conjuntos pequeños y sintéticos; no predicen el rendimiento en dictado real.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beshkenadze/Murmator-Edit-EN-v5
- Modelo base: https://huggingface.co/google/electra-small-discriminator/tree/fa8239aadc095e9164941d05878b98afe9b953c3
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech/tree/b7da294fe3a70dd96df6640893f2a5dfc2c87638
- Paper de DisfluencySpeech: https://arxiv.org/abs/2406.08820
- Evaluación Omni Bench English Quick: https://bench.bshk.app/result/sha256%3A72b6cd9c0b6c2c9a7332c03757cc12cda47baa26a02c8a448f1fdab69a6218ef
- Documentación de uv: https://docs.astral.sh/uv/
