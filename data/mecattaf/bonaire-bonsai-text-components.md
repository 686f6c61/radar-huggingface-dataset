# mecattaf/Bonaire-Bonsai-Text-Components

## Resumen

Bonaire-Bonsai-Text-Components es un repositorio de componentes preparados para el procesamiento de texto de la familia Ternary-Bonsai, publicado por el usuario mecattaf. No contiene pesos neuronales ni un modelo ejecutable: se trata de un tokenizador nativo en formato GGUF y de la plantilla Jinja exacta compartida por las variantes Bonsai 2B y 9B de prism-ml. El paquete esta pensado como material de investigacion reproducible, con evidencia de calificacion en CPU y trazabilidad de hashes.

El componente conserva la totalidad del vocabulario original: 248.320 filas de tokens con sus tipos y 247.587 fusiones (merges). El fichero `component/tokenizer.gguf` ocupa 10.941.280 bytes y la plantilla `component/chat_template.jinja` 7756 bytes, copiada sin normalizacion. El autor advierte explicitamente de que el GGUF no debe renombrarse a `tokenizer.json` ni tratarse como un modelo ejecutable, ya que `inference_supported` es `false` y `console_qualified` tambien es `false`.

La relevancia de este repositorio es acotada pero util: sirve para verificar la equivalencia exacta de tokenizacion y plantilla de chat entre las variantes 2B y 9B de Ternary-Bonsai, y documenta una diferencia critica entre el frontend GGUF/Prism (que preserva los bytes UTF-8) y el JSON original de Hugging Face (que aplica normalizacion NFC), lo que impide usarlos de forma intercambiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (componente de tokenizacion; sin grafo de inferencia) |
| Parametros totales | no disponible (no se distribuyen pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona un historial de 16K no calificado) |
| Tipos de cuantizacion | no disponible (el componente no es un modelo cuantizado; el base es Ternary-Bonsai en GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (tokenizador y plantilla); el codigo Bonaire hereda GPL-3.0; la dependencia Prism es MIT |
| Formato de pesos | GGUF (solo tokenizador) y Jinja (plantilla de chat); sin safetensors |

## Arquitectura y entrenamiento

No aplica en sentido estricto: este repositorio no incluye arquitectura neuronal, datos de entrenamiento ni proceso de alineacion. Lo que distribuye es un tokenizador en formato GGUF con 248.320 entradas de vocabulario y 247.587 merges, mas una plantilla Jinja de chat compartida por los modelos base Ternary-Bonsai 2B y 9B. El tokenizador deriva del vocabulario de los modelos base de prism-ml, que a su vez se asocian a un linaje tipo Qwen (la model card menciona un fixture `qwen35` con vocabulario distinto).

La innovacion tecnica del paquete es la trazabilidad y la calificacion: `engine-source.json` fija el commit publico de preparacion y verificacion, con hashes de fuentes criticas y digest del arbol limpio; `component/manifest.json` vincula la preparacion y `component/component-manifest.json` vincula la carpeta de fuentes y evidencia; el `checksums.json` raiz hashea todos los ficheros subidos excepto el mismo. Las comprobaciones nativas de vocabulario y plantilla comun superan 108 comparaciones sobre 25 textos y 8 fixtures de chat, y hay verificaciones independientes sobre los 248.320 IDs de lookup. Las 243 filas no usadas solo cuentan con evidencia de lookup y pieza, no de codificacion de texto activa.

## Capacidades

- Tokenizacion de texto con preservacion de bytes UTF-8 en el frontend GGUF/Prism.
- Plantilla de chat Jinja compartida entre las variantes 2B y 9B.
- Verificacion de equivalencia de vocabulario y plantilla mediante fixtures de texto y de chat.
- Trazabilidad criptografica de fuentes y artefactos (hashes SHA256 y manifiestos).
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision.
- No incluye soporte de tool calling ni de agentes.
- No incluye capacidades multilingues declaradas.
- No incluye modo thinking operativo (la model card advierte que el 2B base tiene un modo thinking por defecto distinto).

## Casos de uso

- Auditoria de tokenizacion en pipelines de evaluacion: permite comprobar que un texto se segmenta igual en el frontend GGUF/Prism y en el JSON original de Hugging Face, detectando divergencias por normalizacion NFC.
- Reproducibilidad de experimentos: los manifiestos y checksums permiten fijar exactamente el tokenizador y la plantilla usados en un articulo o benchmark, evitando deriva entre ejecuciones.
- Validacion de plantillas de chat: sirve para verificar que la plantilla Jinja compartida por 2B y 9B produce los mismos turnos y delimitadores antes de desplegar cualquiera de los dos modelos.
- Integracion en herramientas de analisis de vocabulario: los 248.320 IDs con evidencia de lookup permiten estudiar cobertura, tokens no usados y distribucion del vocabulario sin cargar pesos.
- Base para pruebas de regresion en CI: los fixtures de texto y de chat documentados pueden incorporarse como tests que detecten cambios accidentales en tokenizador o plantilla.
- Documentacion de licencias en productos derivados: la separacion explicita entre Apache-2.0 (datos), GPL-3.0 (codigo Bonaire) y MIT (Prism) facilita el cumplimiento en auditorias de distribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta evidencia de calificacion funcional: 108 comparaciones superadas sobre 25 textos y 8 fixtures de chat, verificaciones independientes sobre los 248.320 IDs de lookup, y una comparacion fallida documentada frente a HF-NFC junto con cinco controles negativos.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos ni grafo de inferencia (`inference_supported: false`).
- GPU recomendadas: no aplica; la calificacion documentada es en CPU.
- Cabe en GPU consumer: no aplica al componente; los modelos base Ternary-Bonsai 2B y 9B son otra distribucion.
- Opciones de despliegue: no hay ejecutable de servido ni binario de runtime nativo distribuido; el paquete esta pensado para inspeccion y verificacion, no para servir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Componente | Contenido | Licencia | Uso previsto |
|---|---|---|---|
| Bonaire-Bonsai-Text-Components | Tokenizador GGUF (248.320 filas, 247.587 merges) y plantilla Jinja | Apache-2.0 (datos), GPL-3.0 (codigo), MIT (Prism) | Verificacion y trazabilidad |
| prism-ml/Ternary-Bonsai-2-2B-gguf | Pesos del modelo base 2B en GGUF | no disponible en la informacion | Inferencia |
| prism-ml/Ternary-Bonsai-2-9B-gguf | Pesos del modelo base 9B en GGUF | no disponible en la informacion | Inferencia |
| Tokenizador JSON original de Hugging Face | Vocabulario en JSON con normalizacion NFC | Apache-2.0 | Uso con transformers |

La diferencia clave frente a los modelos base es que este repositorio no permite inferencia; frente al JSON original, la diferencia es la normalizacion Unicode, que los hace no intercambiables.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni ejecuta inferencia (`inference_supported: false`).
- No debe renombrarse el GGUF a `tokenizer.json` ni tratarse como modelo ejecutable.
- El frontend GGUF/Prism preserva bytes UTF-8, mientras que el JSON original de Hugging Face aplica NFC; no son intercambiables.
- El fixture `qwen35` mencionado tiene un vocabulario distinto y no sirve como referencia de este componente.
- El modelo base 2B tiene un modo thinking por defecto diferente al 9B, lo que afecta a la plantilla de chat.
- Las 243 filas no usadas solo tienen evidencia de lookup y pieza, sin cobertura de codificacion de texto activa.
- No estan calificados: herramientas, entradas multimodales, muestreo, capas del modelo, historial de 16K ni comportamiento en dispositivos fisicos.
- No se distribuye binario de runtime nativo; las licencias Apache-2.0, GPL-3.0 y MIT se mantienen separadas y deben respetarse por separado.
- Riesgo de sesgos y alucinacion: no evaluable en este componente al no contener modelo generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mecattaf/Bonaire-Bonsai-Text-Components
- Modelo base 2B: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf
- Modelo base 9B: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Documentacion completa del componente: https://huggingface.co/mecattaf/Bonaire-Bonsai-Text-Components/blob/main/component/README.md
