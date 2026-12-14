# Gramjr/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Gramjr/Qwen3-4B-Instruct-2507-GGUF es un espejo (mirror) sin modificaciones del archivo cuantizado Q4_K_M del modelo Qwen3-4B-Instruct-2507, desarrollado originalmente por el equipo Qwen de Alibaba. El repositorio no introduce ningún cambio técnico: es una copia byte a byte del GGUF publicado por unsloth, alojada en una ubicación estable para que una función de resumen en dispositivo (on-device) pueda descargar siempre el mismo fichero con un SHA-256 verificable.

El modelo subyacente es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B), pensado para generación de texto, razonamiento y conversación, con licencia Apache-2.0. La versión 2507 corresponde a la iteración de julio de 2025 de la familia Qwen3 Instruct, que elimina el modo de razonamiento explícito de las versiones anteriores y se centra en respuestas directas de tipo instruct.

Su relevancia práctica es doble: por un lado, ofrece un modelo de 4B con licencia permisiva que cabe en hardware de consumo; por otro, este repositorio concreto garantiza reproducibilidad mediante un hash fijado, algo útil en pipelines de despliegue que necesitan artefactos inmutables. No obstante, al ser un espejo, carece de valor añadido respecto al repositorio original de unsloth.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), según el modelo base Qwen/Qwen3-4B-Instruct-2507 |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (atribuible al modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | Q4_K_M (único fichero incluido); el repositorio de origen unsloth ofrece otras variantes |
| Idiomas soportados | ru, en, kk (según etiquetas del repositorio); el modelo base soporta un conjunto más amplio |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero de 2.497.281.120 bytes |
| SHA-256 del fichero | 3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597 |
| Tamaño del repositorio | 2,5 GB |
| Fecha de creación | 2026-12-14 |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base Qwen3-4B-Instruct-2507: un transformer denso de aproximadamente 4B parámetros entrenado por el equipo Qwen de Alibaba. Este repositorio no aporta información sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), y la model card únicamente documenta la procedencia del fichero cuantizado. Cualquier detalle sobre innovaciones técnicas (por ejemplo, modos de razonamiento, decodificación especulativa o atención lineal) debe consultarse en la documentación del modelo original, no en este espejo.

El único aspecto técnico documentado aquí es el proceso de cuantización: el fichero Q4_K_M procede del repositorio de unsloth en la revisión `a06e946bb6b655725eafa393f4a9745d460374c9` y se ha copiado sin alteraciones, verificable mediante el SHA-256 indicado. La etiqueta `imatrix` sugiere que la cuantización se generó con matrices de importancia, aunque la model card no lo detalla explícitamente.

## Capacidades

- Generación de texto conversacional en modo instruct (la variante 2507 elimina el modo de razonamiento extendido de Qwen3 original).
- Razonamiento y respuesta a instrucciones complejas, heredado del modelo base Qwen3-4B-Instruct-2507.
- Generación de código y matemáticas, según las capacidades del modelo base (no verificadas en este repositorio).
- Soporte multilingüe: etiquetado para ruso (ru), inglés (en) y kazajo (kk); el modelo base cubre más idiomas.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema llama.cpp.
- Ejecución en dispositivo (on-device): el caso de uso declarado por el autor es el resumen local de texto.
- No se documentan en este repositorio capacidades de tool calling, agentes, visión ni audio; deben confirmarse en la documentación del modelo base.

## Casos de uso

- Resumen de texto en dispositivo: es el caso de uso declarado por el autor; el fichero Q4_K_M de 2,5 GB permite ejecutar resumen local en portátiles sin conexión, con un hash fijado para descargas reproducibles.
- Despliegue con artefacto inmutable: equipos que necesitan fijar la versión exacta de un modelo en producción pueden referenciar este repositorio y verificar el SHA-256 en el pipeline de CI/CD.
- Asistentes conversacionales ligeros: con 4B parámetros y cuantización Q4_K_M, es viable servir chat multi-turno en una sola GPU de consumo.
- Generación de código asistida en local: integrable en editores o CLI mediante llama.cpp, sin depender de APIs externas.
- Procesamiento de texto en ruso y kazajo: útil para aplicaciones dirigidas a esos mercados donde se requiera inferencia local.
- Prototipado e investigación: modelo de referencia pequeño y permisivo (Apache-2.0) para experimentos de cuantización, evaluación o ajuste fino posterior.
- Educación y demos offline: al caber en hardware modesto, sirve para talleres y entornos sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio no incluye métricas de evaluación; para datos del modelo base debe consultarse la documentación de Qwen/Qwen3-4B-Instruct-2507.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (tamaño del fichero 2,5 GB más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sobradamente.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y servidores compatibles con GGUF como llama-cpp-python o LM Studio. vLLM y TGI no consumen GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gramjr/Qwen3-4B-Instruct-2507-GGUF (este) | 4,02B | no disponible | Apache-2.0 | GGUF Q4_K_M | Espejo byte a byte de unsloth |
| unsloth/Qwen3-4B-Instruct-2507-GGUF | 4,02B | no disponible | Apache-2.0 | GGUF (múltiples cuantizaciones) | Origen del fichero; opción preferible por variedad |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | no disponible | Apache-2.0 | safetensors | Modelo base original; permite cuantizar a medida |
| Llama 3.2 3B Instruct | ~3B | 128K (según documentación de Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamaño similar con licencia más restrictiva |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no aporta mejoras, correcciones ni ajustes respecto al GGUF de unsloth; para recibir actualizaciones conviene usar el repositorio de origen.
- Solo se distribuye la cuantización Q4_K_M; no hay variantes Q5, Q8 ni FP16 en este repositorio.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base; deben asumirse los del modelo Qwen3-4B-Instruct-2507.
- El etiquetado de idiomas (ru, en, kk) puede no reflejar la cobertura real del modelo base, que es más amplia.
- Aunque la licencia es Apache-2.0, conviene revisar el fichero LICENSE copiado del repositorio original para confirmar términos exactos.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica escasa adopción y validación comunitaria.
- El SHA-256 debe verificarse tras la descarga si se usa en producción, ya que es el principal mecanismo de integridad disponible.
- No se documentan garantías de mantenimiento ni soporte por parte del autor del espejo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gramjr/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de cuantización de origen: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
