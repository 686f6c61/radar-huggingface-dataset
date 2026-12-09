# dimitarpg13/semsimula-fock-parflm

## Resumen

Fock-PARFLM v2.1 (Fock-Augmented Property-Attractive-Repulsive Force Language Model) es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del marco Semantic Simulation. No es un transformer: se trata de un modelo de lenguaje de energía libre basado en mecánica lagrangiana, con un sector conservativo definido por un potencial escalar y un mecanismo de "registros virtuales" inspirado en el espacio de Fock que actúa como memoria latente persistente entre posiciones. El checkpoint publicado corresponde a la versión reentrenada tras corregir una fuga causal arquitectónica en el canal reverso, y declara 9,70 de perplejidad en el conjunto de validación de TinyStories.

El modelo está entrenado exclusivamente sobre TinyStories, un corpus sintético de narrativas infantiles cortas, y su tamaño es reducido (el repositorio ocupa 0,1 GB). Su interés no es la competición en benchmarks generales, sino la exploración de alternativas a la atención: inferencia con memoria constante por capa, dinámica geométrica riemanniana y diagnósticos de conservatividad. La model card documenta explícitamente que la ventaja inicialmente reportada frente a la variante Fock Attention (9,30 frente a 9,42) no sobrevivió a la corrección de la fuga, y que el modelo honesto queda 0,28 PPL por detrás de esa alternativa.

Es, por tanto, un artefacto de investigación reproducible y auditable, no un modelo listo para producción. Su relevancia actual reside en la transparencia del proceso de auditoría causal y en la propuesta arquitectónica, más que en su rendimiento absoluto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo lagrangiano con potencial escalar, espacio de Fock de registros virtuales y canal reverso no conservativo |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura sustituye la atención por una dinámica de partículas: cada token se modela como una partícula sometida a fuerzas atractivas y repulsivas derivadas de un potencial escalar, lo que constituye el sector conservativo. Sobre esa base se añade un pool de M=16 registros virtuales en espacio de Fock, con puertas de creación estructuradas en Q/K/V, disciplina de pila LIFO y un canal reverso opcional que introduce no conservatividad. La versión 2.1 incorpora tres correcciones de enrutamiento (temperatura por registro, subespacios de clave por registro e inicialización ortogonal) que eliminan el colapso de enrutamiento de la v2.0. La inferencia tiene memoria O(1) por capa gracias a los registros persistentes.

El entrenamiento se realizó sobre TinyStories durante 16.000 pasos (12,1 horas en la versión corregida, frente a 4,1 horas de la variante con fuga). La corrección de la fuga causal consistió en hacer los registros dependientes de prefijo (`prefix_causal_registers=True`), lo que impide que información de tokens futuros se filtre hacia predicciones pasadas; se certificó con una prueba de perturbación futura bit-exacta (cambio de 0,0 en logits pasados en float64) y con la convergencia entre perplejidad estándar y "honesta" (diferencia ≤0,02 nats). El coste de la corrección fue de +0,40 PPL y un aumento de aproximadamente 3× en tiempo de entrenamiento. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés, limitada al dominio de narrativas simples similar a TinyStories.
- Modelado de lenguaje causal con memoria constante por capa durante la inferencia.
- Diagnósticos de conservatividad y trazabilidad geométrica (geodésicas riemannianas, geometría riemanniana amortiguada) como capacidades instrumentales del marco.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüismo: únicamente inglés.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como referencia reproducible para estudiar dinámicas lagrangianas y mecanismos de espacio de Fock en modelado de lenguaje, con código y notas de auditoría disponibles.
- Estudio de fugas causales en arquitecturas con estado compartido: el par de checkpoints con y sin fuga, y la metodología de prueba de perturbación futura, son un material didáctico directo para auditar modelos con registros globales.
- Experimentos de memoria constante en inferencia: su coste O(1) por capa permite probar despliegues en entornos con memoria muy restringida, aunque el tamaño real del modelo no está documentado.
- Generación de cuentos infantiles sintéticos en inglés: el ajuste sobre TinyStories lo hace adecuado para prototipos de narración simple, sin expectativas de calidad general.
- Validación de marcos geométricos: permite reproducir experimentos sobre geodésicas riemannianas y conservatividad controlada en un modelo de lenguaje de escala pequeña.
- Docencia y divulgación: como ejemplo completo de model card con auditoría post-publicación, es útil para enseñar prácticas de transparencia y verificación de resultados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Conjunto | Métrica | Valor |
|---|---|---|---|
| Generación de texto | TinyStories (validation) | Perplejidad | 9,70 |
| Variante con fuga (referencia) | TinyStories (validation) | Perplejidad | 9,30 |
| Fock Attention (referencia, sin fuga) | TinyStories (validation) | Perplejidad | 9,42 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo de escala muy reducida, pero no se publican parámetros ni huella de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño del repositorio, pero no confirmada por el autor.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada, no es compatible con vLLM, llama.cpp, Ollama ni TGI sin implementación específica; requiere el código del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | PPL TinyStories | Licencia |
|---|---|---|---|---|---|
| Fock-PARFLM v2.1 | Lagrangiana con espacio de Fock | no disponible | no disponible | 9,70 | CC-BY-4.0 |
| Fock Attention (mismo autor) | Atención Fock | no disponible | no disponible | 9,42 | no disponible en la información |
| PARFLM v2.0 (mismo autor) | Lagrangiana con registros | no disponible | no disponible | 9,30 (con fuga) | no disponible en la información |

No se dispone de comparación con modelos convencionales de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha entrenado y evaluado en TinyStories; su competencia fuera de ese dominio es previsiblemente muy limitada.
- Idioma restringido al inglés.
- Riesgo elevado de alucinación y de generación incoherente en prompts ajenos al corpus de entrenamiento.
- La perplejidad declarada (9,70) no está verificada de forma independiente (`verified: false`).
- La ventaja frente a Fock Attention no se sostiene tras la corrección de la fuga; el modelo es 0,28 PPL peor en la comparación honesta.
- El canal reverso está activado, por lo que el modelo no es conservativo de extremo a extremo, a pesar del encuadre del marco.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado ni validado para producción.
- Requiere código personalizado para la inferencia; no hay integración con ecosistemas estándar de despliegue.
- Los sesgos conocidos no están documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Variante Fock Attention: https://huggingface.co/dimitarpg13/semsimula-fock-attention
- Auditoría de fuga causal: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Fock-PARFLM_Causal_Leak_Audit_Results.md
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
