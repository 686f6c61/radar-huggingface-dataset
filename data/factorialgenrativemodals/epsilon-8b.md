# FactorialGenrativeModals/epsilon-8b

## Resumen

Epsilon 8B es una redistribución renombrada de Qwen3-8B, el modelo denso de 8.190.735.360 parámetros desarrollado por el equipo Qwen de Alibaba. No se trata de un modelo original ni de un fine-tuning: los pesos son exactamente los del modelo upstream, convertidos a formato GGUF en cuantización Q4_K_M y empaquetados con un system prompt propio y unos valores de muestreo modificados. El autor de la ficha en Hugging Face es la cuenta FactorialGenrativeModals, que publica el artefacto bajo licencia Apache 2.0 con los avisos de atribución correspondientes.

El interés práctico del repositorio es acotado: ofrece un GGUF listo para consumir en Ollama o llama.cpp con una configuración de inferencia orientada a respuestas rápidas y concisas, desactivando el modo de razonamiento extendido mediante la etiqueta `/no_think` incluida en el prompt de sistema. El modelo base Qwen3-8B aporta una ventana de contexto nativa de 32.768 tokens, ampliable hasta 131.072 con YaRN, y capacidades de generación de texto y código.

La relevancia de esta ficha radica en documentar con precisión qué es y qué no es el artefacto: un envoltorio de conveniencia sobre Qwen3-8B, sin benchmark publicado por el autor y sin capacidades adicionales respecto al original. Cualquier evaluación de rendimiento debe remitirse a las métricas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens por defecto en esta configuracion; 32.768 nativos upstream; 131.072 con YaRN |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones disponibles en el repo upstream Qwen/Qwen3-8B-GGUF |
| Idiomas soportados | no disponibles en la model card; el tag `greek` hace referencia a la familia de nombres, no al idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`epsilon-8b-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B: un transformer denso decoder-only con atención completa, sin mezcla de expertos ni componentes de estado recurrente. El repositorio no aporta información sobre el entrenamiento porque no lo ha realizado: los pesos proceden íntegramente del modelo upstream de Qwen, y la conversión a GGUF fue realizada por el repositorio oficial Qwen/Qwen3-8B-GGUF. No hay datos en la información proporcionada sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO del modelo base.

La única modificación respecto al original es de configuración de inferencia: un system prompt que fija la identidad como "Epsilon 8B", instrucciones de concisión y la etiqueta `/no_think` para suprimir el razonamiento extendido, junto con valores de muestreo por defecto (temperatura 0.3, top-p 0.9 en el ejemplo de llama.cpp). El autor advierte explícitamente de que el renombrado y el cambio de prompt afectan a identidad y estilo, no a capacidad.

## Capacidades

- Generación de texto conversacional en modo directo y conciso, con el razonamiento extendido desactivado por defecto.
- Razonamiento paso a paso bajo demanda: al pasar `--hidethinking` o `"think": true` en la API se recupera el comportamiento de thinking del modelo base, con etiquetas think.
- Generación y asistencia de código, heredada de Qwen3-8B.
- Razonamiento matemático y tareas de lógica de complejidad media, propias de un modelo denso de 8B.
- Soporte multilingüe heredado del modelo base; la model card no enumera idiomas concretos.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio de generación de texto.
- Tool calling y comportamiento agéntico: no documentado en esta model card; debe verificarse contra la documentación de Qwen3-8B.

## Casos de uso

- Asistente de desarrollo en local: con 5 GB de pesos Q4_K_M, el modelo se ejecuta en un portátil con GPU de consumo y ofrece autocompletado, explicación de fragmentos y generación de funciones sin conexión a servicios externos.
- Chat de soporte técnico de primer nivel: la ventana de 8.192 tokens configurada permite conversaciones multi-turno con historial y documentación adjunta, y el modo sin thinking reduce la latencia en respuestas rutinarias.
- Automatización de scripts en CI: integrado vía llama.cpp u Ollama en pipelines para generar mensajes de commit, resumir diffs o producir documentación de cambios a partir del contexto del repositorio.
- Prototipado rápido de aplicaciones LLM: al ser un GGUF compatible con Ollama, sirve para validar flujos de prompting y evaluación antes de migrar a un despliegue con vLLM sobre los pesos safetensors originales.
- Procesamiento por lotes de textos en hardware modesto: clasificación, extracción de entidades y resumen de documentos cortos con una única GPU de 8-12 GB de VRAM.
- Base para experimentos de prompt engineering: al estar el system prompt aislado en el Modelfile, permite comparar estilos de respuesta y valores de muestreo sin tocar los pesos.
- Entorno educativo y de investigación: reproducción de experimentos con un modelo de 8B en una sola máquina, con licencia Apache 2.0 que facilita su uso y redistribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Benchmark pending" y advierte de que, cuando existan, procederán de una única máquina sin GPU y no serán representativos. Para métricas de referencia debe consultarse la model card de Qwen/Qwen3-8B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0-5,5 GB para el archivo Q4_K_M, más overhead de contexto KV; con 8.192 tokens de contexto conviene reservar 6-7 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso local; A10, L4, A100 o H100 para servicio concurrente.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 8 GB o más de VRAM en Q4_K_M; en 6 GB requiere reducir contexto.
- Opciones de despliegue: Ollama mediante el Modelfile incluido, llama.cpp (`llama-cli`, `llama-server`), y cualquier runtime compatible con GGUF. Para los pesos safetensors originales, vLLM o TGI.
- Latencia y throughput: no disponibles; dependen del hardware y del modo thinking. El modo sin thinking reduce el número de tokens generados por respuesta y, por tanto, la latencia percibida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Epsilon 8B | 8,19B | 8.192 por defecto (32.768 nativo) | GGUF Q4_K_M | Apache 2.0 | Redistribucion de Qwen3-8B con prompt propio |
| Qwen/Qwen3-8B | 8,19B | 32.768 (131.072 con YaRN) | safetensors, GGUF | Apache 2.0 | Modelo upstream; referencia para benchmarks y capacidades |
| Llama 3.1 8B Instruct | 8,03B | 131.072 | safetensors, GGUF | Llama 3.1 Community License | Alternativa con licencia no Apache y restricciones de uso |
| Mistral 7B Instruct | 7,24B | 32.768 | safetensors, GGUF | Apache 2.0 | Menor numero de parametros; contexto equivalente |

La comparación de rendimiento entre estos modelos no puede establecerse con los datos de esta ficha, ya que Epsilon 8B no publica métricas propias. Al compartir pesos con Qwen3-8B, su comportamiento debe ser equivalente al de este último con la misma cuantización.

## Limitaciones y advertencias

- No es un modelo nuevo ni afinado: renombrar los pesos y cambiar el system prompt no altera las capacidades ni los sesgos del modelo base.
- La identidad "Epsilon 8B" es una convención del prompt, no una característica del modelo; puede romperse con prompts adversariales o contextos largos.
- La cuantización Q4_K_M introduce una pérdida de calidad respecto a los pesos safetensors originales, especialmente en tareas de código y matemáticas.
- El contexto por defecto está recortado a 8.192 tokens por velocidad; para casos que requieran más contexto hay que reconfigurar el runtime y asumir mayor consumo de VRAM.
- No hay benchmarks publicados por el autor; cualquier afirmación de rendimiento debe verificarse contra Qwen3-8B.
- Riesgo de alucinación inherente a los modelos de 8B, sin mitigaciones adicionales documentadas.
- Licencia Apache 2.0 permisiva para uso comercial, pero se debe conservar el archivo NOTICE y la atribución a Qwen, tal como exige el propio repositorio.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no está afiliado ni respaldado por los autores originales; conviene evaluar su procedencia antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FactorialGenrativeModals/epsilon-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- GGUF oficial del modelo base: https://huggingface.co/Qwen/Qwen3-8B-GGUF
