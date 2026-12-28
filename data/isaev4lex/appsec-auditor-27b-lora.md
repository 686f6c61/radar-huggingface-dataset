# isaev4lex/AppSec-Auditor-27B-LoRA

## Resumen

AppSec-Auditor-27B-LoRA es un adaptador LoRA de código abierto (licencia Apache-2.0) publicado por el usuario isaev4lex para auditoría defensiva de seguridad en código y revisión de ingeniería. Se construye sobre el modelo base Qwen/Qwen3.8-27B, un modelo de 27,8 mil millones de parámetros con 64 capas (48 de atención lineal y 16 de atención completa) y una ventana máxima de 262 000 posiciones. El adaptador se aplica únicamente a las proyecciones del decodificador de texto, dejando congelado el torre de visión del modelo base.

El modelo resuelve tareas de análisis de causa raíz de vulnerabilidades clasificadas según CWE, con trazas de flujo de datos y grafo de llamadas, verificación de fronteras de autorización y de bloqueo, barrido de clases de equivalencia de escritores, lectores, bloqueos y workers hermanos, generación de parches de remediación en formato `git apply` con pruebas de regresión negativas y síntesis de reglas Semgrep YAML con baja tasa de ruido. Su relevancia actual reside en que trata la supresión de falsos positivos como un resultado de primera clase (`verdict: "no_issues"` sin hallazgos ni parche sobre código seguro) y en que todo el entrenamiento se realizó con profesores de pesos abiertos.

El artefacto publicado en este repositorio es el adaptador LoRA (1,9 GB), destinado a fine-tuning adicional o a servicio LoRA con vLLM. El autor publica además variantes separadas: pesos fusionados en BF16, cuantizaciones GGUF y una versión MLX de 4 bits.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida (48 capas de atención lineal y 16 de atención completa), adaptador LoRA sobre proyecciones del decodificador de texto |
| Parametros totales | 27,8 mil millones en el modelo base Qwen/Qwen3.8-27B (el adaptador LoRA no declara su número de parámetros) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262 000 posiciones en el modelo base; el entrenamiento SFT usó longitudes de secuencia de 16k a 32k |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors sin cuantizar; el autor publica GGUF `UD-IQ4_XS`, `UD-Q4_K_XL`, `Q5_K_M` y `Q8_0`, además de una variante MLX de 4 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); cuantizaciones GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo hereda de Qwen/Qwen3.8-27B una arquitectura de decodificador con 64 capas, de las cuales 48 emplean atención lineal y 16 atención completa, con un máximo de 262 000 posiciones de contexto. La variante LoRA de este repositorio ajusta exclusivamente las proyecciones del decodificador de texto y mantiene congelado el torre de visión del modelo base.

El entrenamiento documentado se divide en tres etapas. La etapa S3 de destilación de trazas emplea únicamente profesores de pesos abiertos y licencia Apache-2.0 (Qwen/Qwen3.8-27B y google/gemma-4-31B-it), filtrados mediante recompensas verificables deterministas del pipeline `pipeline/rewards`, sin salidas de APIs cerradas. La etapa S4 de SFT usa rsLoRA en BF16 con rango 64 y alfa 64, longitudes de secuencia de 16k a 32k y parada temprana sobre validación disjunta por familia. La etapa S5 de alineamiento combina alineamiento de preferencias ORPO y recompensas verificables sobre pares de margen de recompensa compuesta determinista: puerta de formato, penalización dominante de -2,0 por falsos positivos sobre código seguro o corregido, F1 de localización, recuerdo de clases de equivalencia, tasa de acierto de trazas, verificación de parches en sandbox, higiene de código y política de herramientas.

## Capacidades

- Generación de texto y razonamiento técnico orientado a revisión de seguridad y auditoría de ingeniería.
- Análisis de causa raíz de vulnerabilidades según CWE con trazas de flujo de datos y de grafo de llamadas.
- Verificación de fronteras de autorización y de bloqueo (por ejemplo, controles de acceso, IDOR y políticas de nivel de fila).
- Barrido de clases de equivalencia de escritores, lectores, bloqueos y workers hermanos para detectar y corregir todas las instancias del mismo patrón.
- Emisión de parches de remediación unificados listos para `git apply`, acompañados de pruebas de regresión negativas de frontera.
- Síntesis de reglas Semgrep en YAML con bajo nivel de ruido.
- Supresión explícita de falsos positivos: emisión de `verdict: "no_issues"` sin hallazgos ni parche sobre código seguro.
- Evaluación de revisiones de `git diff` y de pull requests en repositorios locales.
- Capacidad conversacional y de generación de texto (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Integración con herramientas y servidores de inferencia locales mediante la CLI `appsec-auditor` y backends Ollama, llama.cpp, LM Studio, MLX y vLLM.
- Capacidades multilingües: solo inglés declarado.
- Visión: no disponible como capacidad operativa en este adaptador (el torre de visión del modelo base permanece congelado).

## Casos de uso

- Revisión de seguridad de repositorios locales: la CLI `appsec-auditor audit .` ejecuta el modelo sobre el árbol de código con backend Ollama, llama.cpp o vLLM y devuelve hallazgos CWE con trazas de flujo de datos, aprovechando la ventana de hasta 262 000 posiciones para cubrir múltiples ficheros y grafos de llamadas en una sola pasada.
- Revisión de pull requests y de `git diff`: el comando `appsec-auditor diff main...HEAD` analiza únicamente los cambios de una rama frente a la principal, lo que encaja con revisiones de PR en integración continua y mantiene el coste de inferencia acotado al delta.
- Generación de parches de remediación aplicables: el modelo emite diffs unificados listos para `git apply` con pruebas de regresión negativas de frontera, de modo que un pipeline puede aplicar el parche en una rama y ejecutar la prueba generada para validar la corrección.
- Detección de vulnerabilidades multi-fichero de tipo carrera, IDOR o RLS: el barrido de clases de equivalencia de escritores, lectores, bloqueos y workers hermanos ataca patrones que aparecen repetidos en varios módulos, un escenario evaluado explícitamente en el conjunto E2 del autor.
- Síntesis de reglas Semgrep para el equipo de seguridad: el modelo traduce hallazgos confirmados a reglas YAML de bajo ruido, lo que permite convertir una auditoría puntual en detección estática reutilizable en el repositorio.
- Auditoría de configuración de infraestructura y CI/CD: el conjunto E3 del autor evalúa la localización de hallazgos en ficheros de infraestructura y flujos de integración continua, un caso donde el modelo base de 27,8 B parámetros cabe en una GPU de 80 GB o en cuantizaciones de 4 bits.
- Reducción de ruido en alertas existentes: el modelo tiene recompensa explícita por responder `verdict: "no_issues"` sobre código seguro, por lo que puede usarse como segunda opinión que filtre falsos positivos de analizadores estáticos antes de escalar al equipo.
- Despliegue en estaciones de trabajo de desarrollo: las variantes GGUF `UD-IQ4_XS` y MLX de 4 bits caben en equipos de 24 GB de memoria unificada, lo que permite auditar código sensible sin salir de la máquina local ni enviar código a APIs externas.

## Benchmarks y rendimiento

El autor define varias suites de evaluación (E1 de pares CVE con partición temporal posterior al 5 de agosto de 2026 y repositorios disjuntos, E2 multi-fichero, E3 infraestructura y CI/CD, E4 benchmarks públicos, E5 estudio de caso con 46 hallazgos nunca vistos en entrenamiento y E6 política de agente), pero en la información disponible todas las celdas de resultados figuran como `TBD`. No hay cifras publicadas.

| Sistema | Tasa de detección (E1) | Falsa alarma sobre CVE corregidos | Precisión emparejada (P-C) | F1 de localización | Validez del parche |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | TBD | TBD | TBD | TBD | TBD |
| Gemma-4-31B-it | TBD | TBD | TBD | TBD | TBD |
| Semgrep OSS | TBD | TBD | TBD | TBD | TBD |
| AppSec-Auditor-27B (BF16) | TBD | TBD | TBD | TBD | TBD |
| AppSec-Auditor-27B (GGUF UD-IQ4_XS) | TBD | TBD | TBD | TBD | TBD |
| AppSec-Auditor-27B (GGUF UD-Q4_K_XL) | TBD | TBD | TBD | TBD | TBD |

Los conjuntos E2, E3, E4, E6 y la ablación entre SFT y SFT+GRPO también aparecen con todos sus valores como `TBD`. La metodología declarada fija un prompt fijo (`eval-prompt-v1`), temperatura 0,0 y semilla 0.

## Requisitos de hardware

- Adaptador LoRA: 1,9 GB de repositorio; por sí solo no permite inferencia, requiere cargar el modelo base Qwen/Qwen3.8-27B de 27,8 B parámetros.
- Modelo fusionado en BF16: peso completo de 27,8 B parámetros; el autor lo destina a H100, A100 de 80 GB o configuraciones multi-GPU (estimación de memoria en torno a 56 GB solo para pesos).
- Cuantización GGUF `UD-Q4_K_XL`: orientada a GPU de 24 GB como RTX 3090 o RTX 4090, con granulación calibrada con imatrix en dominio.
- Cuantización GGUF `UD-IQ4_XS`: orientada a Mac con Apple Silicon de 24 GB, con aproximadamente 2 GB de KV cache a 32k de contexto según el autor.
- Cuantizaciones GGUF `Q5_K_M` y `Q8_0`: requieren 32 GB o más de memoria unificada o 48 GB o más de VRAM.
- Variante MLX 4-bit: para Mac con Apple Silicon de 24 GB o más, con backend nativo `mlx-lm` en proceso.
- Cabe en GPU de consumo: sí, mediante las cuantizaciones de 4 bits en tarjetas de 24 GB (RTX 3090, RTX 4090) y en Mac de 24 GB de memoria unificada.
- Opciones de despliegue: servicio LoRA con vLLM, Ollama (`ollama create`), llama.cpp (`llama-server` con `--ctx-size 32768 --reasoning-format none -np 2`), LM Studio mediante `release/lmstudio-preset.json` y MLX en macOS.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Resultados publicados |
|---|---|---|---|---|---|
| AppSec-Auditor-27B-LoRA | 27,8 B (base) | 262 000 posiciones | Auditoría de seguridad defensiva, CWE, parches y Semgrep | Apache-2.0 | TBD en todas las suites |
| Qwen/Qwen3.8-27B | 27,8 B | 262 000 posiciones | Modelo generalista base | Apache-2.0 | TBD en las suites del autor |
| google/gemma-4-31B-it | No disponible | No disponible | Modelo generalista instruido, usado como profesor en la destilación | No disponible en la búsqueda | TBD en las suites del autor |
| Semgrep OSS | No aplica (analizador estático) | No aplica | Detección estática por reglas | No disponible en la búsqueda | TBD en las suites del autor |

No hay datos numéricos publicados que permitan establecer comparaciones de rendimiento entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- Todas las tablas de resultados de evaluación están sin rellenar (`TBD`): no existe evidencia numérica pública de que el modelo supere al modelo base, a Gemma-4-31B-it o a Semgrep OSS en las suites declaradas.
- El único idioma soportado es el inglés, lo que limita su uso en repositorios con documentación, comentarios o requisitos en otros idiomas.
- El artefacto de este repositorio es un adaptador LoRA: sin el modelo base Qwen/Qwen3.8-27B no es utilizable, y el autor no indica su número exacto de parámetros de adaptador.
- Riesgo de alucinación en la generación de parches y reglas Semgrep: el autor mitiga con verificación en sandbox y pruebas de regresión negativas, pero no hay cifras de validez de parche publicadas.
- Sesgos no documentados: la model card no describe sesgos conocidos ni composición del conjunto de entrenamiento más allá de los profesores empleados.
- Alcance restringido: el autor excluye explícitamente el uso para pruebas de seguridad ofensivas; cualquier aplicación ofensiva queda fuera de la intención declarada del modelo.
- Etiqueta `qwen3_5` en los metadatos frente a `modelo base Qwen/Qwen3.8-27B`: hay una inconsistencia de nomenclatura en las etiquetas del repositorio que conviene verificar antes de fijar dependencias.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero las cuantizaciones y variantes derivadas publicadas en otros repositorios deberían revisarse individualmente.
- Rendimiento en producción no medido: no se publican latencias ni throughput para ninguno de los backends declarados.
- Las variantes cuantizadas de 4 bits caben en 24 GB, pero el modelo a 32k de contexto consume aproximadamente 2 GB solo de KV cache según el autor, por lo que el margen efectivo en gafas de 24 GB es más ajustado de lo que sugiere el tamaño de los pesos.

## Enlaces

- Hugging Face del adaptador LoRA: https://huggingface.co/isaev4lex/AppSec-Auditor-27B-LoRA
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante BF16 fusionada (referenciada en la model card): `isaev4lex/AppSec-Auditor-27B`
- Variante GGUF (referenciada en la model card): `isaev4lex/AppSec-Auditor-27B-GGUF`
- Variante MLX 4-bit (referenciada en la model card): `isaev4lex/AppSec-Auditor-27B-MLX-4bit`
- Estudio de caso público citado en la evaluación E5: https://github.com/isaev4lex/product-security-review-case-study
- Radio de confianza del repositorio: 0 descargas y 0 me gusta en el momento de la consulta; repositorio creado el 26 de diciembre de 2026 y actualizado el 28 de diciembre de 2026.
