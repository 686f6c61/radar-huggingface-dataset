# crisptechdev/vrel

## Resumen

Vrel es una familia de modelos de lenguaje de escala minúscula desarrollada desde cero por Crisp Tech. Se compone de tres versiones independientes (0.1.0, 0.2.0 y 0.3.0) de entre 13,9 y 27,8 millones de parámetros, entrenadas sobre una única GPU de consumo (RTX 4060) sin pesos preentrenados ni código de modelos externos. El autor implementó tokenizador, capas, atención, optimizador y bucle de entrenamiento propios.

El modelo no está diseñado para asistencia general ni para seguir instrucciones: su única función es continuar texto en el estilo aprendido, fundamentalmente relatos cortos infantiles del dataset TinyStories. No responde preguntas, no mantiene conversaciones y no ejecuta tool calling. Su valor es divulgativo y experimental: demuestra con métricas reales (pérdida de validación y perplejidad) cómo aprende un transformer pequeño.

La versión más reciente (0.3.0, 14,0M de parámetros) se entrenó mediante destilación desde Vrel 0.2 como profesor y alcanza una perplejidad de 3,7 sobre 27.630 historias de validación, frente a 3,6 de 0.2. La licencia es MIT tanto para código como para pesos, y el repositorio completo ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementación propia; detalles de capas y atención no disponibles) |
| Parametros totales | 13,9M (0.1.0) / 27,8M (0.2.0) / 14,0M (0.3.0) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos distribuidos en 8 bits; no se documentan otros formatos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | Pesos propios en 8 bits junto a `model.json`, tokenizador y código Vrel; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

Vrel es un transformer decoder-only escrito íntegramente desde cero: tokenizador propio, capas, mecanismo de atención, optimizador y bucle de entrenamiento, sin reutilizar implementaciones de terceros. El entrenamiento partió de pesos aleatorios en una única RTX 4060. No se especifican en la información disponible el número de capas, dimensiones ocultas, cabezas de atención ni la longitud de contexto, ni tampoco el número exacto de tokens de entrenamiento más allá de las cifras de validación.

Cada versión se entrenó con datos distintos. Vrel 0.1.0 usó 67 novelas de dominio público de Project Gutenberg. Vrel 0.2.0 se entrenó sobre TinyStories (2,7 millones de relatos cortos). Vrel 0.3.0 aplicó destilación usando Vrel 0.2 como profesor sobre TinyStories, logrando la mitad de parámetros con una pérdida de validación de 1,303 (perplejidad 3,7) frente a 1,278 (perplejidad 3,6) de 0.2.0. Las métricas de 0.2 y 0.3 se calculan sobre 27.630 historias reservadas (5,58M de tokens); la línea base de bigramas obtiene 3,514 de pérdida (perplejidad 33,6). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Continuación de texto en estilo narrativo infantil, aprendido de TinyStories.
- Generación de relatos cortos coherentes a nivel local (frases y párrafos breves).
- Generación determinista mediante semilla (`seed`), útil para reproducibilidad.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No responde preguntas ni sigue instrucciones.
- No mantiene conversaciones multi-turno.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Docencia sobre entrenamiento de LLM: sirve para ilustrar el ciclo completo (tokenizador, atención, optimizador, bucle de entrenamiento) con un modelo que cabe en 0,1 GB y se entrena en una GPU de consumo.
- Experimentos de destilación: la comparación entre 0.2.0 (profesor) y 0.3.0 (alumno) permite estudiar cómo un modelo de 14M iguala casi la perplejidad de uno de 27,8M sobre el mismo corpus.
- Generación de cuentos sintéticos para pruebas: produce relatos breves en inglés útiles para poblar pipelines de test de procesamiento de lenguaje natural sin coste de API.
- Benchmark de infraestructura: con 148 tokens/s en RTX 4060 y 170 tokens/s en 4 hilos de CPU (0.3.0), sirve para validar entornos de inferencia y comparar latencias en hardware modesto.
- Reproducción de investigación: al incluir tokenizador, `model.json` y código en cada carpeta de versión, permite replicar resultados de pérdida y perplejidad de forma autocontenida.
- Educación en evaluación de modelos: la comparación con la línea base de bigramas (perplejidad 33,6 frente a 3,6-3,7) ejemplifica cómo medir si un modelo realmente aprende estructura lingüística.

## Benchmarks y rendimiento

| Metrica | Vrel 0.1.0 | Vrel 0.2.0 | Vrel 0.3.0 | Baseline bigramas |
|---|---|---|---|---|
| Parametros | 13,9M | 27,8M | 14,0M | No aplica |
| Corpus de entrenamiento | 67 novelas de Gutenberg | TinyStories (2,7M relatos) | TinyStories (destilado de 0.2) | No aplica |
| Pérdida de validación | 3,637 | 1,278 | 1,303 | 3,514 |
| Perplejidad | 38,0 | 3,6 | 3,7 | 33,6 |
| Tokens/s en RTX 4060 | No disponible | 139 | 148 | No aplica |
| Tokens/s en 4 hilos de CPU | No disponible | 126 | 170 | No aplica |

Las métricas de 0.2 y 0.3 se evalúan sobre 27.630 historias reservadas (5,58M de tokens). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB; los pesos en 8 bits de cada versión caben holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU de consumo; el autor reporta entrenamiento e inferencia en una RTX 4060.
- Cabe en GPU de consumo: sí, en cualquier modelo con al menos unos pocos cientos de MB de VRAM libre (GTX 1060 en adelante, RTX 3060/4060, etc.).
- CPU: funciona en 4 hilos con 170 tokens/s (versión 0.3.0).
- Opciones de despliegue: el código propio de Vrel (carpeta de versión con `vrel.generate.load`) y el estudio de terminal Lyss (`pipx install git+https://github.com/crisptech/lyss`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 148 tokens/s en RTX 4060 y 170 tokens/s en 4 hilos de CPU para 0.3.0; 139 y 126 tokens/s respectivamente para 0.2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vrel 0.3.0 | 14,0M | No disponible | Desde cero, destilado de Vrel 0.2 sobre TinyStories | MIT | Hugging Face (crisptechdev/vrel) |
| Vrel 0.2.0 | 27,8M | No disponible | Desde cero sobre TinyStories | MIT | Hugging Face (crisptechdev/vrel) |
| TinyStories (modelos de referencia de Eldan y Li, 2023) | 1M-33M (rango del paper) | No disponible | Entrenados sobre TinyStories | No disponible en la información proporcionada | No disponible en la información proporcionada |
| GPT-2 small | 124M | 1024 tokens | Preentrenamiento web a gran escala | MIT | Hugging Face (openai-community/gpt2) |

La comparación con GPT-2 small es únicamente de escala: Vrel es aproximadamente nueve veces menor y no compite en capacidades generales. No se dispone de datos de benchmarks cruzados con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No sigue instrucciones ni responde preguntas: cualquier uso como asistente conversacional producirá resultados incorrectos.
- Solo inglés; no hay soporte multilingüe.
- Entrenado exclusivamente con relatos infantiles (0.2 y 0.3) o novelas de Gutenberg (0.1), por lo que su dominio es extremadamente estrecho y tenderá a derivar hacia narrativa infantil.
- Riesgo alto de alucinación fuera del estilo aprendido; no es fiable para datos factuales.
- Longitud de contexto no documentada, lo que impide planificar usos con entradas largas.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus TinyStories fue generado por GPT-4, lo que puede heredar sesgos de ese modelo en el texto.
- Licencia MIT permite uso comercial de código y pesos, pero el corpus TinyStories está bajo CDLA-Sharing-1.0 y las novelas de 0.1 son de dominio público solo en EE. UU.; conviene revisar la procedencia de los datos si se redistribuyen derivados.
- Formato de pesos propietario (8 bits + `model.json`), sin soporte en ecosistemas estándar como llama.cpp o vLLM, lo que limita su integración en producción.
- No apto para producción en tareas de usuario final; su propósito declarado es divulgativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crisptechdev/vrel
- Código del modelo: https://github.com/crisptech/vrel
- Estudio de terminal Lyss: https://github.com/crisptech/lyss
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
