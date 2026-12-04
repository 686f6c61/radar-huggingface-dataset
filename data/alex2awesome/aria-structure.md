# alex2awesome/aria-structure

## Resumen

Aria-Structure es una colección de checkpoints fine-tuneados sobre el modelo de generación musical simbólica Aria (EleutherAI), publicada por Alexander Spangher y Dario Soatto en el contexto del trabajo "Aria-Structure: Methods for Structural Reasoning in Music". El objetivo del modelo es resolver un problema concreto de la generación musical simbólica: la continuidad estructural. En lugar de generar música plausible pero sin forma, el modelo se entrena para manejar estructuras del tipo A/B/A, donde un intérprete presenta un tema A, lo interrumpe con una idea B y el modelo debe desarrollar B y regresar de forma coherente a A.

Los checkpoints se construyen sobre `loubb/aria-medium-base`, un transformer de 650M parámetros con vocabulario de 17.728 tokens (el tokenizador de Aria más un token especial). El repositorio incluye tres variantes de pesos en bf16 que cubren distintos métodos descritos en el paper: transiciones cortas (~4 s de interrupción), transiciones largas (~18 s) y una variante de continuación alineada a partitura con token de retorno (`<RETURN>`). Todo el material se distribuye bajo licencia Apache-2.0.

La relevancia actual es doble: por un lado, aporta una metodología reproducible para evaluar razonamiento estructural en música simbólica mediante tests de escucha ciegos; por otro, publica los pesos y el código de inferencia necesarios para reproducir los experimentos, algo poco habitual en este subcampo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Aria medium, EleutherAI) |
| Parámetros totales | 650M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (modelo de música simbólica, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Aria medium, un transformer decoder-only de 650M parámetros especializado en música simbólica (representación tipo MIDI tokenizada). El vocabulario de 17.728 tokens corresponde al tokenizador original de Aria más un token especial añadido por el autor para cada variante: `<INT>` en los checkpoints de transición y `<RETURN>` en el checkpoint cont2.

El entrenamiento es un fine-tuning supervisado (SFT) sobre tres recetas distintas. Los checkpoints `transition-short` y `transition-long` se entrenan con estructuras A/B/A extraídas de interpretaciones reales, insertando el token `<INT>` en el onset de la interrupción; la diferencia entre ambos es la duración de la interrupción (~4 s frente a ~18 s). El checkpoint `cont2` se entrena con datos de PianoCoRe-A alineados a partitura y secciones COSIATEC, usando el token `<RETURN>` como señal de retorno al tema. Los métodos sin entrenamiento del paper (snip, cfg-static, cfg-sched) se aplican directamente sobre el modelo base y no requieren estos checkpoints.

## Capacidades

- Generación de música simbólica en formato MIDI, orientada a piano.
- Continuación estructural de una interpretación: desarrollo de una idea B y retorno coherente al tema A.
- Manejo de interrupciones de distinta duración (~4 s y ~18 s) mediante checkpoints especializados.
- Uso de tokens de control explícitos (`<INT>`, `<RETURN>`) para marcar eventos estructurales.
- Integración con el código de inferencia del repositorio GitHub, que gestiona carga de pesos, tokenizador y escritura de MIDI.
- No se han documentado capacidades de tool calling, agentes, visión, audio o multilingüismo textual.

## Casos de uso

- Investigación en generación musical simbólica: reproducción de los experimentos del paper sobre razonamiento estructural A/B/A con los checkpoints publicados.
- Composición asistida: un intérprete toca un tema, el modelo propone un desarrollo y el músico evalúa el retorno al tema original en un flujo interactivo.
- Evaluación de modelos musicales: uso del material de tests de escucha ciegos (`blindconv.tar.gz`, 84 clips; `blindpair.tar.gz`, 60 comparaciones) para medir la percepción humana de la coherencia estructural.
- Docencia y divulgación: demostraciones de cómo un modelo pequeño (650M) puede aprender estructura musical con fine-tuning específico y tokens de control.
- Baseline para comparativas: punto de partida para nuevos métodos de razonamiento estructural en música simbólica, con pesos y código reproducibles.
- Prototipado de herramientas MIDI: integración en scripts que leen un tema y una interrupción desde archivos `.mid` y generan una toma completa (`write_take`) para su escucha o análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paper asociado incluye una tabla (Tabla 1) con resultados de tests de escucha ciegos, pero los valores numéricos no se recogen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: un modelo de 650M parámetros en bf16 ocupa aproximadamente 1,3 GB de pesos; con overhead de activaciones y contexto, se estima un uso de VRAM en torno a 2-4 GB en inferencia, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) debería ser suficiente; para entrenamiento o lotes grandes se recomienda A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: el repositorio usa `aria.inference.model_cuda.TransformerLM` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aria-Structure (este) | 650M | no disponible | Música simbólica con estructura A/B/A | Apache-2.0 | Hugging Face + GitHub |
| Aria medium base (`loubb/aria-medium-base`) | 650M | no disponible | Música simbólica general | no disponible en la información | Hugging Face |
| Otros modelos de música simbólica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de nicho: solo genera música simbólica (MIDI), no texto, audio ni otras modalidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validación externa.
- Los tests de escucha son la principal validación, pero los resultados numéricos no están disponibles en la información proporcionada.
- El modelo requiere un tokenizador con el token especial correspondiente; usar el tokenizador estándar de Aria sin añadirlo puede romper la inferencia.
- Riesgo de alucinación musical: puede generar continuaciones plausibles pero sin retorno real al tema; de ahí la existencia de tests de escucha específicos.
- No se documentan sesgos, limitaciones de contexto ni comportamiento multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `loubb/aria-medium-base`, no detallada en la información disponible.
- El formato de pesos es safetensors en bf16; no se publican versiones cuantizadas (GGUF, etc.), lo que limita el despliegue en entornos con poca VRAM sin conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/alex2awesome/aria-structure
- Repositorio GitHub (código, uso y resultados): https://github.com/alex2awesome/aria-structure
- Modelo base Aria (EleutherAI): https://github.com/EleutherAI/aria
- Modelo base en Hugging Face: https://huggingface.co/loubb/aria-medium-base
