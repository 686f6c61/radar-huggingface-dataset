# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-fock-g1

## Resumen

Fock-G1 es un checkpoint de investigación de 26,6 millones de parámetros desarrollado por dimitarpg13 dentro del marco Semantic Simulation. Se trata de un modelo de lenguaje no-transformer, sin atención, que sustituye el mecanismo de self-attention por una dinámica de flujo de gradiente sobre un potencial escalar aprendido V_theta, con forma de mezcla gaussiana anisotrópica condicionada por profundidad y regularización de acoplamiento de Fock. El modelo se presenta como la ablación de primer orden del checkpoint "segundo orden" del mismo autor: misma arquitectura, mismos datos, misma semilla y mismo presupuesto de entrenamiento, pero con el término de memoria de velocidad forzado a cero en cada capa.

El resultado principal declarado es una perplejidad de validación de 8,95 en TinyStories, ligeramente mejor que el 9,04 del ancla de segundo orden, dentro de la banda de ruido pre-registrada de 1,00 PPL. El autor sostiene además que los potenciales V_theta aprendidos por ambos checkpoints son más parecidos entre sí que dos checkpoints de segundo orden entrenados con distintos coeficientes de amortiguamiento, lo que sugiere que, a esta escala y corpus, el término inercial no altera sustancialmente la solución aprendida.

Su relevancia es fundamentalmente metodológica: explora si las arquitecturas de lenguaje basadas en energía y mecánica lagrangiana pueden competir con transformers a pequeña escala, y publica una ablación controlada del orden de la dinámica. No es un modelo listo para producción: está entrenado solo con TinyStories, en inglés, y el propio autor advierte que los resultados no se generalizan automáticamente a otros corpus ni a escala OpenWebText.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No-transformer, sin atención; lenguaje conservativo con potencial escalar V_theta (mezcla gaussiana anisotrópica multi-contexto condicionada por profundidad), integrador de flujo de gradiente de primer orden, acoplamiento de Fock |
| Parámetros totales | 26,6M |
| Parámetros activos | No aplica (no es MoE; el autor menciona enrutamiento disperso entre las etiquetas, sin cifras) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo abandona el transformer y la atención. Cada capa actualiza el estado oculto mediante una regla de primer orden del tipo `h_new = LN(h + beta*f)`, donde la fuerza `f` deriva analíticamente del gradiente de un potencial escalar V_theta. Ese potencial se parametriza como una mezcla gaussiana anisotrópica con precisión de bajo rango, condicionada por la profundidad de la capa y por múltiples contextos, lo que produce un potencial acotado y estructurado con gradiente analítico. El acoplamiento de Fock introduce un término de regularización entre canales. La inferencia es de memoria constante y el autor reivindica interpretabilidad mediante "registros virtuales" y geodesias riemannianas.

El checkpoint es la ablación de primer orden del ancla de segundo orden: se elimina la memoria de velocidad `delta = h - h_prev` que alimenta la integración amortiguada de Störmer–Verlet, de modo que no hay búfer de velocidad ni coeficiente de amortiguamiento en inferencia. Arquitectura, datos, semilla, presupuesto y hiperparámetros son idénticos al ancla. El entrenamiento se realizó sobre el dataset TinyStories (roneneldan/TinyStories) y, según la model card, se entrenó desde el paso 0 con `prefix_causal_registers=True`, sin reentrenamiento posterior para corregir fugas causales, y superó las pruebas de perturbación futura bit-exacta y de comparación de PPL honesta frente a estándar. No se detallan el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés a escala TinyStories: el modelo está entrenado para producir narrativas cortas y simples.
- Modelado de lenguaje autorregresivo con cálculo de perplejidad.
- Inferencia con memoria constante respecto a la longitud de secuencia, gracias a la ausencia de atención y a la dinámica de potencial.
- Gradiente analítico del potencial, lo que facilita el análisis interpretativo de la dinámica interna.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo inglés.
- Capacidades especiales: modo de pensamiento, visión o audio no disponibles. El autor documenta registros virtuales, enrutamiento disperso y control de conservatividad como propiedades de investigación, no como funcionalidades de producto.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado frente al ancla de segundo orden para estudiar si el término inercial aporta ventaja a pequeña escala. Es adecuado porque ambos checkpoints comparten arquitectura, datos y semilla.
- Ablaciones de orden de dinámica: el modelo permite aislar el efecto del integrador (primer orden frente a Störmer–Verlet amortiguado) sobre la pérdida y sobre la forma del potencial aprendido, sin confundirlo con cambios de datos o hiperparámetros.
- Estudio de interpretabilidad de potenciales aprendidos: el gradiente analítico de V_theta permite inspeccionar espectros de curvatura, anisotropía de pozos, entropía de pesos de mezcla y espaciado de atractores, útil para analizar qué representa internamente el modelo.
- Experimentos de memoria constante en inferencia: al no usar atención, el coste de memoria no crece con la longitud de contexto, lo que lo hace útil para prototipos de generación de secuencias largas en entornos con VRAM limitada.
- Docencia y divulgación sobre modelos basados en energía: un modelo de 26,6M de parámetros y 0,3 GB de repositorio es viable para demostrar mecánica lagrangiana aplicada a lenguaje en un portátil.
- Reproducción de resultados de investigación: el checkpoint publicado permite verificar la afirmación de PPL 8,95 y las comparaciones de potenciales descritas en la model card.
- Generación de cuentos sintéticos simples para aumentar datasets de juguete: dado su entrenamiento en TinyStories, puede producir narrativas infantiles breves, aunque con calidad y diversidad limitadas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Métrica | Valor | Verificado |
|---|---|---|---|
| TinyStories (validation) | Perplejidad | 8,95 | No |

Comparación interna con el ancla de segundo orden del mismo autor, según la model card:

| Modelo | Orden de dinámica | Perplejidad (TinyStories validation) |
|---|---|---|
| Fock-G1 (este modelo) | Primer orden (flujo de gradiente) | 8,95 |
| Ancla Fock de segundo orden | Störmer–Verlet amortiguado | 9,04 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,6M de parámetros, en fp32 serían aproximadamente 0,11 GB de pesos; en fp16, unos 0,05 GB. El repositorio completo ocupa 0,3 GB. La memoria de activaciones es constante respecto a la longitud de secuencia según el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, y previsiblemente en CPU para inferencia de baja latencia.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada y sin atención, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin implementación propia del integrador y del potencial. El despliegue requiere cargar el código del autor en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad TinyStories | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fock-G1 (este modelo) | 26,6M | No disponible | 8,95 | CC-BY-4.0 | Hugging Face |
| Ancla Fock de segundo orden (dimitarpg13) | 26,6M | No disponible | 9,04 | No disponible en la información | Hugging Face |
| Transformers pequeños tipo GPT-2 small | 124M | 1024 tokens | No disponible en la información | MIT (GPT-2) | Hugging Face |

La comparación con modelos convencionales de tamaño similar no está disponible en la información proporcionada; el autor solo publica la comparación interna con su ancla de segundo orden.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas generales de lenguaje.
- Entrenado exclusivamente con TinyStories, un corpus de narrativas infantiles simples; el vocabulario, la sintaxis y los temas están severamente acotados.
- Solo inglés; no hay soporte multilingüe declarado.
- Los resultados de perplejidad no están verificados de forma independiente (`verified: false`) y provienen de una única semilla.
- El propio autor advierte que los resultados no se generalizan automáticamente a otros corpus ni a escala OpenWebText; la equivalencia entre primer y segundo orden es dependiente de corpus y escala.
- Riesgo de alucinación: no evaluado en la información disponible; en un modelo de 26,6M entrenado con cuentos, la generación de hechos es irrelevante y poco fiable.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con TinyStories, hereda los sesgos de ese corpus sintético.
- Longitud de contexto: no especificada, lo que impide planificar despliegues con secuencias largas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero la falta de soporte en runtimes estándar limita su aplicabilidad práctica.
- Sin compatibilidad con herramientas de despliegue habituales (vLLM, llama.cpp, Ollama, TGI); requiere código propio.
- No se documentan cuantizaciones ni formatos GGUF, lo que dificulta el despliegue en entornos de bajos recursos pese al pequeño tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta-fock-g1
- Ancla de segundo orden: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
