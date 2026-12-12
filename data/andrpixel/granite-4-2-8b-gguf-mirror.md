# AndrPixel/granite-4.2-8b-GGUF-mirror

## Resumen

Este repositorio no contiene un modelo original, sino un espejo no oficial (mirror) del archivo cuantizado `granite-4.2-8b-Q4_K_M.gguf` publicado por IBM en el repositorio `ibm-granite/granite-4.2-8b-GGUF`. El autor del espejo, AndrPixel, declara que la copia es byte a byte idéntica al original en la revisión `40810e10af3567962da08f06a982d795f4238bd5`, con SHA-256 `16a9369d0805f80b7377d25d87f937a90c05dc04ad79173a52001e42c9aab311`. Por tanto, las capacidades reales del modelo corresponden a Granite 4.2 8B de IBM, no a una variante entrenada por el autor del espejo.

El modelo subyacente es un transformer denso de 8.791.592.960 parámetros (aproximadamente 8,8 mil millones), distribuido en formato GGUF con cuantización Q4_K_M, lo que reduce el peso del repositorio a unos 5,3 GB. Está etiquetado como conversacional y compatible con endpoints, y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de dicha licencia.

La relevancia de este repositorio es logística más que técnica: sirve como réplica de un artefacto de inferencia local para probar aplicaciones que consumen GGUF (por ejemplo, entornos de servidor propio), y permite verificar la integridad del archivo mediante el hash declarado. No se dispone de información sobre el pipeline, los idiomas soportados ni la model card técnica original dentro de los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Granite 4.2 8B de IBM; no se detalla en la informacion proporcionada) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este espejo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens, la composición del dataset ni las técnicas de alineación (RLHF, DPO u otras) del modelo Granite 4.2 8B en los materiales proporcionados. El espejo no aporta model card técnica propia: su README se limita a documentar la procedencia del archivo, la revisión de origen y el hash SHA-256 de verificación.

El único dato técnico verificable es el tamaño del modelo (8.791.592.960 parámetros según los metadatos de safetensors) y el formato de distribución: un único archivo GGUF cuantizado en Q4_K_M, pensado para inferencia local con motores compatibles con GGUF. Cualquier afirmación sobre innovaciones arquitectónicas (atención lineal, decodificación especulativa, mezcla de expertos) requeriría consultar la documentación oficial de IBM, que no forma parte de la información disponible.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational`, lo que indica que el modelo está ajustado para diálogo multi-turno.
- Inferencia local en formato GGUF: compatible con motores de ejecución que consumen este formato.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse a través de infraestructuras de endpoints compatibles.
- Capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Pruebas de integración de aplicaciones de servidor de IA: el espejo se publicó explícitamente para testear la aplicación "Мой сервер с ИИ" (mi servidor con IA), por lo que encaja como artefacto de validación de pipelines de despliegue local con GGUF.
- Verificación de integridad de artefactos: el hash SHA-256 declarado permite comprobar que una descarga coincide byte a byte con el original de IBM, útil en cadenas de suministro de modelos.
- Inferencia local en estaciones de trabajo: con 5,3 GB en Q4_K_M, el archivo puede cargarse en equipos con memoria unificada o GPU de gama media para tareas de chat y generación de texto.
- Desarrollo de asistentes conversacionales autoalojados: al ser un modelo etiquetado como conversacional, sirve para prototipar chatbots internos sin depender de APIs externas.
- Réplica de referencia en entornos con acceso restringido al repositorio original: permite disponer del mismo artefacto cuando el acceso a `ibm-granite` no está disponible.
- Evaluación comparativa de cuantizaciones: útil como punto de partida Q4_K_M para medir calidad frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB para el archivo Q4_K_M, más overhead de contexto KV cache (depende de la longitud de contexto configurada, no disponible).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar GPUs consumer con 8 GB o más de VRAM, pero no se confirma.
- ¿Cabe en GPU consumer? Con 5,3 GB de pesos en Q4_K_M, es probable que quepa en GPUs de 8 GB, aunque no se dispone de confirmación oficial.
- Opciones de despliegue: motores compatibles con GGUF (llama.cpp, Ollama, entre otros); no se especifican en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no debe citarse como publicación del desarrollador original (IBM); la autoría y los derechos corresponden a `ibm-granite`.
- El espejo contiene un único archivo (Q4_K_M); no ofrece otras cuantizaciones ni pesos sin cuantizar.
- No se dispone de model card técnica, benchmarks, idiomas soportados ni longitud de contexto en la información proporcionada, lo que impide evaluar sesgos, alucinación o limitaciones idiomáticas con rigor.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de licencia y atribución; el README indica que el archivo `LICENSE` proviene de la revisión original.
- Riesgo de cadena de suministro: al ser un mirror de terceros, conviene verificar el SHA-256 declarado antes de usar el archivo en producción.
- No se garantiza que el espejo se mantenga actualizado respecto al repositorio original de IBM.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AndrPixel/granite-4.2-8b-GGUF-mirror
- Repositorio original del modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF
- Revisión de origen citada: `40810e10af3567962da08f06a982d795f4238bd5` (en el repositorio de IBM)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
