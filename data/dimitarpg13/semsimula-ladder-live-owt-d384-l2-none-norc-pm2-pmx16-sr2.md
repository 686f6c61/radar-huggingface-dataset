# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2` es un modelo de lenguaje experimental desarrollado por el usuario independiente dimitarpg13 dentro de su programa de investigación "Semantic Simulation". No es un transformer: se trata de un modelo de lenguaje conservativo (conservative-language-model) basado en mecánica lagrangiana y potenciales escalares, con dinámica de segundo orden, inferencia sin atención y memoria constante. Pertenece a la tercera generación del "ladder study" del autor, un conjunto de ablaciones de mecanismos pre-registradas sobre OpenWebText.

La variante concreta incorpora dos "pozos de modo de Poisson" (Poisson-mode wells, PM2) frente a las 64 del modelo PMX de referencia, manteniendo el resto del diseño idéntico: dimensión oculta 384, dos capas, integración BAOAB con gradientes vivos y potencial gaussiano anisotrópico. El objetivo del experimento es determinar si el núcleo conservativo necesita dinámica de segundo orden (velocidad e inercia) o si un modelo de primer orden entrenado igual rinde de forma comparable.

Su relevancia es fundamentalmente investigadora: con 690 descargas y sin likes, es un artefacto de ablación reproducible que documenta con rigor una comparación pareada (mismo presupuesto de 532,48 millones de tokens, misma semilla, mismos lotes) entre variantes de primer y segundo orden. Su perplexity de validación de 54,71 en OpenWebText es modesta y no compite con modelos de producción, pero el valor está en la metodología controlada y en la exploración de arquitecturas alternativas al transformer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, dinámica de segundo orden (lagrangiana) con potencial escalar gaussiano anisotrópico y 2 pozos de modo de Poisson |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrenado y evaluado con bloques de 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (pytorch); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo sustituye el mecanismo de atención por un sistema dinámico conservativo: un potencial escalar V_θ define un campo de fuerzas, y la evolución del estado se integra mediante el esquema BAOAB (integrador simplético de dinámica de Langevin), con los pozos de modo de Poisson y los modos rígidos de V_θ integrados exactamente como un muelle amortiguado. La velocidad se transmite de capa a capa, lo que constituye la dinámica de segundo orden que el estudio compara contra su gemelo de primer orden. La geometría se describe como riemanniana, con geodésicas y métrica de Jacobi, y el espacio de estados se organiza en un formalismo de espacio de Fock con registros de modo de Poisson.

El entrenamiento emplea exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × lote 32 × bloque 512), con el calendario y presupuesto del ladder de tercera generación, arrancando desde el paso 0 con semilla 0. La comparación con su gemelo de primer orden es pareada: ambos ven los mismos lotes de entrenamiento y evaluación, y sus cambios de evaluación paso a paso correlacionan a 0,999. El experimento está pre-registrado en las notas del autor. No se documenta en la información disponible el uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Generación de texto autoregresiva en inglés, con decodificación de memoria constante (sin caché KV de atención).
- Modelado de lenguaje a nivel de token con contexto de bloque de 512 tokens.
- Razonamiento de lenguaje natural de carácter básico, limitado por su tamaño y presupuesto de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: únicamente inglés.
- No dispone de modo de pensamiento (thinking), visión ni audio.
- Capacidad especial: inferencia con memoria constante independiente de la longitud de contexto, derivada de su naturaleza sin atención.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado para estudiar si la dinámica de segundo orden aporta ventajas frente a la de primer orden en modelos conservativos, gracias a su diseño pareado y pre-registrado.
- Reproducción de ablaciones de mecanismos: el modelo documenta el efecto de reducir los pozos de modo de Poisson de 64 a 2, útil para validar hipótesis sobre la contribución marginal de componentes arquitectónicos.
- Estudio de eficiencia en inferencia: su memoria constante permite experimentar con generación de secuencias largas sin el crecimiento cuadrático de la atención, en entornos de investigación con recursos limitados.
- Benchmarking de modelos energy-based: puede emplearse como referencia en trabajos que comparen modelos basados en energía con modelos autorregresivos convencionales sobre OpenWebText.
- Docencia y divulgación: ilustra de forma concreta cómo se construye un modelo de lenguaje desde principios físicos (lagrangianos, integradores simplécticos) en lugar de atención.
- Validación de pipelines de evaluación pareada: su infraestructura de evaluación por pasos con correlación 0,999 entre gemelos es reutilizable para metodologías de comparación estadística de modelos pequeños.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplexity (bloque 512, asentada) | 54,71 |

Comparación pareada dentro del estudio del autor (perplexity de validación, bloque 512):

| Variante | Segundo orden | Primer orden | Diferencia |
|---|---:|---:|---:|
| OpenWebText, 2 pozos (PM2) | 54,71 | 53,81 | −1,6% |
| OpenWebText, 16 pozos | 54,24 | 53,73 | −0,9% |
| OpenWebText, 64 pozos (PMX) | 54,63 | 54,02 | −1,1% |
| OpenWebText, sin pozos (SR2) | 58,32 | 61,16 | +4,9% |

El mejor valor registrado durante el entrenamiento fue 52,77 en el paso 31.000; la cifra asentada es la media de las tres últimas evaluaciones (54,64, 54,87, 54,61). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,3 GB, lo que sugiere que los pesos en fp32 caben holgadamente en cualquier GPU consumer moderna (menos de 1 GB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; para entrenamiento o evaluación a gran escala se recomiendan A100 o H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada y sin atención, no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa; requiere el código del autor para cargar los pesos.
- Latencia y throughput: no disponibles; la memoria constante en inferencia es una ventaja teórica, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplexity (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PM2-PMX16 (este modelo) | no disponible | 512 (entrenamiento) | 54,71 | CC BY 4.0 | Hugging Face |
| FO-b-PM2-PMX16 (gemelo primer orden) | no disponible | 512 | 53,81 | CC BY 4.0 | Hugging Face |
| PMX-K16 (16 pozos, segundo orden) | no disponible | 512 | 54,24 | CC BY 4.0 | Hugging Face |
| SR2 (sin pozos, segundo orden) | no disponible | 512 | 58,32 | CC BY 4.0 | Hugging Face |

No se dispone de comparación con modelos de lenguaje convencionales de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está pensado para uso en producción ni para aplicaciones comerciales reales.
- Perplexity elevada (54,71) frente a modelos transformer modernos; la calidad de generación será limitada.
- Solo inglés; sin soporte multilingüe.
- Contexto efectivo de 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Riesgo alto de alucinación y de texto incoherente en generaciones largas.
- Sin datos publicados sobre sesgos; al entrenarse en OpenWebText (texto web sin filtrar) hereda los sesgos de esa fuente.
- No es compatible con herramientas estándar de despliegue (vLLM, llama.cpp, Ollama); requiere código propio.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero la madurez del modelo hace desaconsejable ese uso.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Modelo PMX de referencia (64 pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Variante de 16 pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante sin pozos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (OpenWebText ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper y notas: https://github.com/dimitarpg13/semsimula-paper
