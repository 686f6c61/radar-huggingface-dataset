# dendriteholdings/Ingot-VI-35B

## Resumen

Ingot-VI-35B es un espejo público de un modelo cuantizado en formato GGUF que ganó en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo maestro fijo (en este caso Qwen/Qwen4-35B-A3B) y el validador premia la copia que más se aproxima a él medida por divergencia KL sobre las distribuciones de siguiente token. El modelo lo publica el usuario dendriteholdings a partir del envío del minero con hotkey `5Ccm6FZeEfGCSFxkUgLc6xQiHH9ggxgLUj1qycVkprEHcHxc` (uid 44), y los pesos son exactamente la subida del minero, byte a byte.

Se trata, por tanto, de una cuantización de 35B de parámetrosn activos con arquitectura basada en el modelo Qwen4-35B-A3B, distribuida como archivo GGUF de aproximadamente 17,8 GB y pensada para ejecutarse con el fork de llama.cpp de DendriteLabs, no con llama.cpp estándar. Su relevancia es doble: por un lado demuestra el uso de subredes descentralizadas como mecanismo de evaluación de cuantizaciones; por otro, ofrece una alternativa de pesos ligeros para desplegar el modelo maestro en hardware más modesto manteniendo una fidelidad medible frente a la versión BF16.

La ficha se basa únicamente en la información disponible en el Hub y en la model card; los datos no confirmados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen/Qwen4-35B-A3B (transformer de mezcla de expertos, segun el modelo base); no se detalla la arquitectura interna en la model card |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (aproximadamente 55,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (formato exacto y bits no detallados; el repo ocupa 17,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Ingot-VI-35B.gguf`) |

## Arquitectura y entrenamiento

Ingot-VI-35B no se entrena desde cero: es una cuantización del modelo base Qwen/Qwen4-35B-A3B, con relación declarada `base_model_relation: quantized`. El proceso de obtención es una competición en la subred Ingot de Bittensor, donde los mineros envían cuantizaciones del mismo modelo maestro y el validador mide la divergencia KL entre la distribución de siguiente token del candidato y la del profesor en BF16 sobre los tokens de respuesta de cada dominio, ponderada por la cuota de muestras de cada dominio. Cuanto menor es la KL, más fiel es la cuantización. El envío ganador obtuvo una KL de 0,11040 frente a 0,11830 del modelo anterior que batió en la misma evaluación.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni procesos de RLHF o DPO, ya que no hubo entrenamiento supervisado ni ajuste por refuerzo en el sentido habitual: el único proceso documentado es la cuantización evaluada por fidelidad al profesor. El archivo GGUF conserva el diseño y el tokenizador de dendriteholdings/Ingot-genesis-35B-10GB, pero los pesos son los del minero. La ejecución requiere el fork de DendriteLabs de llama.cpp (fork a su vez de PrismML) en el commit `40e2018`, con opciones como `--jinja` y `--spec-type ngram-mod` (decodificación especulativa basada en n-gramas). Para entrada de imágenes puede añadirse el proyector multimodal del repositorio Ingot-genesis-35B-Q2, aunque el autor advierte que se creó para genesis y la calidad visual no está probada para estos pesos.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y código: capacidades presumibles por el modelo base, aunque no hay evaluación publicada específica para esta cuantización.
- Soporte de tool calling y function calling: no confirmado en la model card; depende del modelo base.
- Uso en agentes y razonamiento multi-paso: no confirmado.
- Capacidad multilingüe: no disponible (el modelo base sí es multilingüe, pero no se documenta para esta cuantización).
- Entrada multimodal opcional mediante el proyector mmproj del repo Ingot-genesis-35B-Q2, con calidad no verificada.
- Decodificación especulativa nativa a través de `--spec-type ngram-mod` en el fork de llama.cpp, orientada a acelerar la inferencia.
- Compatible con endpoints y con el pipeline `text-generation` del Hub.

## Casos de uso

- Evaluación de cuantizaciones en subredes descentralizadas: el modelo sirve como referencia pública de un envío ganador en Ingot, útil para investigadores que diseñan o auditan mecanismos de validación por divergencia KL.
- Despliegue local en estaciones de trabajo con GPU de gama alta: al ser GGUF de 17,8 GB y ejecutable con llama.cpp, permite instalar el modelo en una máquina con 24-48 GB de VRAM sin depender de servidores externos.
- Servidor de chat conversacional mediante `llama-server`: el comando documentado con `-ngl 99 -fa on --jinja` levanta una API compatible con OpenAI para integrar el modelo en aplicaciones de conversación.
- Inferencia acelerada con decodificación especulativa n-gramas: el soporte `--spec-type ngram-mod` reduce latencia en tareas de generación repetitiva o con mucha coincidencia con el contexto, como resúmenes y extracción de datos.
- Experimentación con cuantización y fidelidad: útil para comparar cómo distintas cuantizaciones del mismo profesor afectan a la calidad y para entrenar o calibrar validadores.
- Integración en pipelines de investigación sobre Bittensor: desarrolladores que construyan validadores de la subred Ingot pueden usar este modelo como muestra real de un envío aceptado.
- Prototipado multilingüe o de código (con reservas): si el modelo base Qwen4-35B-A3B mantiene sus capacidades, esta cuantización sirve para pruebas de generación de código y matemáticas en local, aunque no hay benchmarks propios publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato métrico proporcionado es la divergencia KL frente al profesor BF16 en la evaluación de la subred:

| Metrica | Ingot-VI-35B (ganador) | Modelo que batió |
|---|---|---|
| KL(profesor ‖ modelo), evaluacion completa | 0,11040 | 0,11830 |

No hay tablas de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18-20 GB para el archivo GGUF de 17,8 GB más overhead de contexto y caché KV; el tamaño exacto de contexto no está documentado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 (24 GB) para cargar el modelo completo en una única GPU.
- Compatibilidad con GPU de consumo: sí cabe en una RTX 4090 (24 GB) si se limita la longitud de contexto; en GPUs de 16 GB o menos habría que usar offload parcial a CPU con `-ngl` reducido, con la pérdida de rendimiento correspondiente.
- Opciones de despliegue: llama-server del fork DendriteLabs de llama.cpp (commit `40e2018`, compilado con `-DGGML_CUDA=ON`); no es compatible con llama.cpp estándar según el autor. Otras herramientas (vLLM, TGI, Ollama) no están documentadas para este formato.
- Latencia y throughput: no disponibles de forma cifrada; el uso de `--spec-type ngram-mod` apunta a una aceleración mediante decodificación especulativa de n-gramas, pero no se publican números.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ingot-VI-35B | 55,5B totales (activos no disponibles) | no disponible | no disponible | GGUF en Hugging Face (dendriteholdings) | Cuantización ganadora en subred Ingot, requiere fork de llama.cpp |
| Qwen/Qwen4-35B-A3B | 35B activos (según nomenclatura) | no disponible | no disponible en esta información | Hugging Face | Modelo base original en BF16 |
| dendriteholdings/Ingot-genesis-35B-10GB | no disponible | no disponible | no disponible | GGUF en Hugging Face | Mismo diseño y tokenizador; sirve de referencia para el formato |
| dendriteholdings/Ingot-genesis-35B-Q2 | no disponible | no disponible | no disponible | GGUF en Hugging Face | Incluye proyector mmproj para entrada de imagen |

No se dispone de comparativas con modelos de la misma categoría fuera del ecosistema Ingot/Qwen.

## Limitaciones y advertencias

- Licencia no especificada: la model card y los metadatos del Hub no indican licencia, por lo que el uso comercial queda en zona de incertidumbre y conviene consultar las condiciones del modelo base Qwen4-35B-A3B.
- Incompatibilidad con llama.cpp estándar: requiere el fork de DendriteLabs en un commit concreto (`40e2018`); otras distribuciones puede que no carguen el archivo.
- Idiomas no documentados: se desconoce el rendimiento real por idioma en esta cuantización.
- Riesgo de alucinación: al ser una cuantización, puede degradar matices frente al BF16; la KL de 0,11 indica una fidelidad alta pero no nula.
- Capacidad multimodal no verificada: el proyector mmproj es del repositorio genesis y el autor explícitamente advierte que la calidad de imagen no se ha probado.
- Sin benchmarks estándar: no hay datos de MMLU, HumanEval u otros, lo que dificulta comparar con alternativas.
- Contexto desconocido: el tamaño de ventana no está documentado, por lo que las aplicaciones con contexto largo no pueden dimensionarse con seguridad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un espejo reciente con poca validación de la comunidad.
- El modelo es una copia del envío de un minero concreto en Bittensor; su calidad depende de la evaluación de la subred y no de una validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VI-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de formato: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-10GB
- Repositorio con proyector multimodal: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
