# ahmedihamdy/Ornith-1.5-35B-A3B-OptiQ-DFLASH2-4bit

## Resumen

Ornith-1.5-35B-A3B-OptiQ-DFLASH2-4bit es una compilación comunitaria en formato MLX de 4 bits del modelo Ornith 1.5 35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades multimodales (texto e imagen), razonamiento previo a la respuesta y llamada a herramientas, empaquetada junto con su modelo borrador DFlash2 para decodificación especulativa. Lo publica el usuario ahmedihamdy sobre los pesos de mlx-community/Ornith-1.5-35B-A3B-OptiQ-4bit y jzinno/Ornith-1.5-35B-A3B-DFlash2, y está pensado para ejecutarse en Apple Silicon a través de la aplicación Astronomical.

El modelo resuelve el problema de servir un MoE de 35B parámetros en un Mac con memoria unificada limitada: la cuantización mixta de 4 bits reduce el repositorio a unos 24,6 GB y la decodificación especulativa con árbol de borradores permite generar hasta cuatro tokens por paso de verificación, acelerando la inferencia sin cambiar la distribución de salida del modelo objetivo. Su ventana de contexto alcanza los 262.144 tokens, lo que lo sitúa en la liga de los modelos de contexto largo para uso local.

Es relevante ahora porque demuestra un patrón de despliegue práctico: pesos publicados sin recuantizar, borrador empaquetado en la carpeta `drafter` del propio repositorio, kernels de atención específicos para la GPU M5 y verificación criptográfica de cada archivo mediante `astronomical-build.json`. La licencia Apache 2.0 facilita su adopción comercial, aunque el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia qwen3_5_moe |
| Parametros totales | 34.660.608.768 (aproximadamente 34,7B) |
| Parametros activos | Aproximadamente 3B (8 de 256 expertos por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits con precisión mixta (OptiQ); pesos MLX |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; repositorio de aproximadamente 24,6 GB (descarga de aproximadamente 23 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 256 expertos en total, de los que se activan 8 por token, lo que da unos 3B parámetros activos sobre 34,7B totales. Incorpora una torre de visión que permite entrada image-text-to-text, y el pipeline declarado en Hugging Face es precisamente ese. El modelo base incluye un modo de razonamiento previo a la respuesta y soporte de llamada a herramientas, según la model card.

Sobre el entrenamiento no hay datos en la información disponible: no se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica de esta compilación concreta es la decodificación especulativa con árbol de borradores: el modelo DFlash2 propone 3 tokens más allá del actual, la estructura se ramifica donde el borrador no es seguro, y el modelo objetivo verifica las 4 filas en un solo paso, aceptando cada token con el que coincide más uno propio, hasta 4 tokens por ronda. Además, desde 2.048 tokens de contexto la atención del árbol usa un kernel para la GPU M5 que lee la conversación una vez para las cuatro filas (15,1 ms a 64k tokens frente a 27,9 ms de la ruta general). Los pesos no se recuantizaron ni reentrenaron: son los archivos originales de las dos revisiones fuente, con SHA-256 registrado por archivo.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento previo a la respuesta.
- Comprensión de imágenes y respuesta sobre ellas (pipeline image-text-to-text).
- Llamada a herramientas y funciones, con compatibilidad con las APIs de OpenAI y Anthropic a través de Astronomical.
- Ejecución como agente de código: la model card documenta `astronomical launch claude`, `codex` y `opencode`.
- Conversaciones de hasta 262.144 tokens, con atención optimizada para contexto largo en GPU M5.
- Decodificación especulativa integrada mediante el borrador DFlash2 empaquetado.
- Capacidades multilingües limitadas al inglés según el campo `language` del repositorio.

## Casos de uso

- Asistencia de código en local: el modelo puede actuar como backend de agentes tipo Claude Code, Codex u OpenCode mediante `astronomical launch`, manteniendo el código y las conversaciones íntegramente en el Mac del desarrollador.
- Análisis de documentos largos: con 262.144 tokens de contexto puede procesar manuales, expedientes o bases de código completas en una sola pasada, y el kernel de atención del árbol mantiene la latencia contenida a partir de 2.048 tokens.
- Preguntas sobre imágenes: la torre de visión permite consultas como "¿qué hay en esta imagen?" desde la CLI con `--image`, útil para inspección de capturas, diagramas o documentos escaneados.
- Automatización de agentes multi-paso: el soporte de tool calling y de las APIs de OpenAI y Anthropic permite conectarlo a frameworks de agentes existentes sin adaptadores propios.
- Procesamiento privado de datos sensibles: al ejecutarse en el propio Mac y no enviar nada fuera del equipo, encaja en flujos con requisitos de confidencialidad donde no se puede usar un servicio en la nube.
- Prototipado e investigación en Apple Silicon: sirve para evaluar comportamiento de MoE de 35B con cuantización de 4 bits y decodificación especulativa en hardware de consumo, con verificación de integridad de pesos por SHA-256.
- Despliegue con presupuesto de memoria ajustado: Astronomical permite fijar un límite de RAM y, por debajo de él, mantiene parte de los expertos en el SSD y los lee bajo demanda, lo que habilita equipos con mucha menos memoria a costa de velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta medidas de latencia del kernel de atención del árbol: 15,1 ms a 64k tokens frente a 27,9 ms de la ruta general, y la indicación de que árboles más grandes que el de 3 tokens de borrador cuestan más de lo que ahorran en este modelo.

## Requisitos de hardware

- Disco: aproximadamente 23 GB de descarga y 24,6 GB de repositorio.
- Memoria: unos 24 GB de memoria de modelo para velocidad completa, configurados como "Maximum model RAM" en Astronomical.
- GPU: Apple Silicon; las kernels de decodificación especulativa usan las unidades matriciales de la GPU de la familia M5, que es la configuración recomendada para decodificación acelerada.
- En Macs sin GPU M5 o con límite de memoria inferior el modelo sigue funcionando, pero decodifica un token por vez como la compilación OptiQ simple.
- Con menos memoria aún, Astronomical mantiene parte de los expertos en el SSD y los lee según necesidad, con la consiguiente penalización de velocidad.
- Despliegue: aplicación Astronomical (macOS 14 o posterior), CLI `astronomical` y servidor local compatible con las APIs de OpenAI y Anthropic para clientes externos.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX y el objetivo es Apple Silicon.
- Throughput y latencia de generación completos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-OptiQ-DFLASH2-4bit (esta ficha) | 34,7B | ~3B (8/256 expertos) | 262.144 | Apache 2.0 | MLX, Astronomical |
| mlx-community/Ornith-1.5-35B-A3B-OptiQ-4bit | 34,7B | ~3B | 262.144 | Apache 2.0 | MLX, sin borrador |
| jzinno/Ornith-1.5-35B-A3B-DFlash2 | no disponible | no disponible | no disponible | no disponible | MLX, solo borrador |
| ornith-ai/Ornith-1.5-35B-A3B | 34,7B | ~3B | 262.144 | no disponible en la información | Pesos originales |

La comparación se limita a las variantes del mismo modelo presentes en la información; no se dispone de datos de benchmarks que permitan contrastarlo con alternativas de otros autores.

## Limitaciones y advertencias

- Es una compilación comunitaria, no un lanzamiento oficial de Ornith; el autor de la model card lo declara explícitamente.
- Solo declara inglés como idioma soportado, lo que limita su uso en castellano u otras lenguas.
- No hay datos publicados de benchmarks, sesgos ni composición del dataset de entrenamiento, por lo que no se puede evaluar su calidad de forma independiente.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- La salida greedy puede diferir ligeramente de la decodificación simple porque algunas kernels matriciales redondean de forma distinta al procesar varias filas a la vez.
- La aceleración por decodificación especulativa requiere GPU de la familia M5; en otro hardware se pierde la ventaja y el rendimiento cae a un token por paso.
- Ejecutar por debajo de los 24 GB de memoria implica lectura de expertos desde SSD, con latencia mucho mayor.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original antes de un uso comercial en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-OptiQ-DFLASH2-4bit
- Modelo base cuantizado: https://huggingface.co/mlx-community/Ornith-1.5-35B-A3B-OptiQ-4bit
- Modelo borrador DFlash2: https://huggingface.co/jzinno/Ornith-1.5-35B-A3B-DFlash2
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Aplicación Astronomical: https://getastronomical.com/
- Descargas de Astronomical: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
