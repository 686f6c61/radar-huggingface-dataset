# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6 es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del proyecto semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar V_θ que empuja cada token a lo largo de un conjunto limitado de direcciones, y cuyos modos rígidos se integran como osciladores amortiguados exactos. Esta variante concreta (K2-R6) es un brazo del estudio de ablación de "pozos" (well screen) de la generación 3, que investiga si un banco menor de pozos de mayor rango puede sustituir al banco grande de SR2.

El modelo tiene 52.955.336 parámetros y está entrenado sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al del resto de modelos de la escalera. Su perplexity de validación asentada es 65,12, frente a 58,32 de SR2 y 49,81 del brazo emparejado a GPT-2. La relevancia es fundamentalmente metodológica: forma parte de un estudio pre-registrado con predicciones y probabilidades declaradas de antemano, y explora arquitecturas alternativas al attention con inferencia de memoria constante.

El modelo es de tipo "solo conservativo" (fully-conservative), sin mecanismo de atención, con geometría riemanniana (métrica de Jacobi) y un integrador exacto BAOAB. Su propósito no es competir con modelos de producción, sino aislar qué componentes de la arquitectura contribuyen al rendimiento mediante ablaciones controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin attention, basado en mecánica lagrangiana con potencial escalar anisotrópico gaussiano, integrador exacto BAOAB, geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 52.955.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,4 GB) |

## Arquitectura y entrenamiento

La arquitectura se aparta del transformer: es un modelo de lenguaje conservativo donde la dinámica de los tokens se rige por un potencial escalar V_θ y mecánica lagrangiana. Los modos rígidos se integran como osciladores amortiguados exactos mediante el integrador BAOAB, y el modelo opera en un espacio tipo Fock (parflm). Incorpora un potencial anisotrópico gaussiano y geometría riemanniana con geodésicas y métrica de Jacobi. La inferencia es de memoria constante, sin attention. El banco de pozos (well bank) de esta variante consta de dos pozos de rango 6, de modo que V_θ empuja cada token a lo largo de como máximo 12 direcciones en lugar de 32; el banco alberga 11.810.306 parámetros.

El entrenamiento usa el mismo corpus (OpenWebText), tokenizador, semilla y calendario que el resto de la escalera, con 532.480.000 tokens vistos en 32.500 pasos (batch de 32, bloque de 512). Se ejecutó en una A100 de 80 GB en 7,85 horas (0,87 s por paso), con memoria pico de 29,4 GB en entrenamiento y 28,8 GB en evaluación. No se registraron pasos omitidos; la norma global del gradiente superó 1,0 en 7 de 650 pasos registrados, todos en el warm-up (pasos 300 a 700, máximo 1,45). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés sobre dominio general (OpenWebText).
- Modelo de investigación orientado a ablación de mecanismos, no a uso general.
- Inferencia de memoria constante gracias a la ausencia de attention.
- Integración exacta de modos rígidos mediante BAOAB.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como brazo de control en estudios que comparan modelos conservativos sin attention frente a transformers con presupuesto de tokens equiparable.
- Ablación de mecanismos: permite aislar el efecto del tamaño y rango del banco de pozos sobre la perplexity, manteniendo constante todo lo demás (datos, semilla, calendario).
- Estudio de eficiencia de memoria en inferencia: su memoria constante sin attention lo hace útil para analizar el coste de inferencia en secuencias largas en entornos de investigación.
- Reproducibilidad metodológica: al formar parte de un estudio pre-registrado con predicciones públicas, sirve para validar protocolos de evaluación y comparación entre variantes.
- Docencia y divulgación: ilustra cómo se diseña una escalera de ablación controlada y cómo se interpretan las brechas de perplexity entre fases de entrenamiento.
- Análisis de dinámica de entrenamiento: los registros de norma de gradiente y las curvas por fase permiten estudiar estabilidad y warm-up en modelos no convencionales.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre OpenWebText, split de validación:

| Metrica | Valor |
|---|---|
| Perplexity de validación (bloque 512, asentada) | 65,12 |
| Perplexity mejor checkpoint (paso 31.000) | 63,07 |
| Perplexity en ventanas de validación (paso 31.000, 16 ventanas) | 65,72 |

Comparativa interna de la escalera (misma data, calendario y semilla):

| Modelo | Pozos × rango | Direcciones | PPL asentada | Frente a GPT-2 |
|---|---|---:|---:|---:|
| Este modelo (K2-R6) | 2 × 6 | 12 | 65,12 | 1,307× |
| SR2 | 8 × 4 | 32 | 58,32 | 1,171× |
| K4-R6 | 4 × 6 | 24 | 59,61 | 1,197× |
| SR2-L1 | 8 × 4 (una capa) | 32 | 69,15 | 1,388× |
| gpt2-matched | — | — | 49,81 | 1,000× |

Evolución de la perplexity de validación por paso (SR2 / K4-R6 / este modelo):

| Paso | Fase | SR2 | K4-R6 | Este modelo |
|---:|---|---:|---:|---:|
| 2.000 | estable | 152,73 | 152,90 | 157,81 |
| 5.000 | estable | 108,36 | 107,17 | 113,86 |
| 10.000 | estable | 85,96 | 82,84 | 92,23 |
| 21.000 | inicio decaimiento | 70,94 | 71,44 | 77,99 |
| 28.000 | decaimiento | 60,72 | 61,73 | 67,40 |
| asentada | — | 58,32 | 59,61 | 65,12 |

Resultados de las predicciones pre-registradas: KS6 (fallo), KS7 (fallo), KS8 (fallo), KS9 (acierto), A1 (acierto).

## Requisitos de hardware

- Entrenamiento: una A100 de 80 GB, 7,85 horas, memoria pico de 29,4 GB.
- Evaluación: memoria pico de 28,8 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; con 52,9 M de parámetros en precisión completa (fp32) serían unos 0,21 GB de pesos, más el estado del integrador, por lo que cabría holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU consumer moderna para inferencia; A100 80 GB para reproducir el entrenamiento.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo es PyTorch puro y requiere código propio del proyecto.
- Latencia y throughput: no disponibles; el autor reporta 0,87 s por paso de entrenamiento, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (K2-R6) | 52,9 M | bloque 512 | 65,12 | CC-BY-4.0 | Hugging Face |
| SR2 (8×4) | 76,6 M (aprox., 23,6 M más) | bloque 512 | 58,32 | CC-BY-4.0 | Hugging Face |
| K4-R6 (4×6) | 76,6 M (aprox.) | bloque 512 | 59,61 | CC-BY-4.0 | Hugging Face |
| gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

El modelo pierde frente a SR2 (+11,7%) y K4-R6 (+9,2%), pero supera a SR2-L1 (−5,8%) y queda un 30,7% por encima de gpt2-matched en perplexity.

## Limitaciones y advertencias

- Perplexity notablemente peor que SR2 y K4-R6: la reducción del banco de pozos degrada el rendimiento en todas las fases, con una brecha que se abre pronto y se ensancha.
- Solo inglés; no se documenta soporte multilingüe.
- Modelo de investigación: no está pensado para producción ni para aplicaciones de usuario final.
- Riesgo de alucinación no evaluado; no hay datos de seguridad ni de sesgos.
- Sin attention ni mecanismos estándar de tool calling o agentes.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para ese fin.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- No se documentan formatos de cuantización ni integraciones con runtimes de inferencia habituales, lo que complica el despliegue.
- Las lecturas de eliminación de pozos sin reentrenamiento sobreestiman la pérdida que tendría un modelo entrenado con el banco menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6
- Modelo base SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Otro brazo del screen (K4-R6): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- SR2 de una capa: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- Brazo emparejado a GPT-2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota del well screen: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Well_Screen_and_Precision.md
