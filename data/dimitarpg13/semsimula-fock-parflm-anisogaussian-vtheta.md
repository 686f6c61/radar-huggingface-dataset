# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta

## Resumen

`semsimula-fock-parflm-anisogaussian-vtheta` es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13` dentro del marco Semantic Simulation. No es un transformer: se trata de un Fock-PARFLM v2.1, un modelo de lenguaje de potencial conservativo (energy-based) que sustituye la atención por una dinámica lagrangiana sobre un potencial escalar `V_theta` estructurado. El checkpoint comparte el andamiaje del resto de la familia: dimensión oculta d=256, 8 capas, 4 canales de contexto xi y 16 registros de Fock, con unos 26,6 M de parámetros totales.

Su particularidad frente al hermano isotrópico es la forma del potencial: cada pozo gaussiano usa una matriz de precisión diagonal más una corrección de bajo rango aprendida de rango 4, lo que produce pozos elipsoidales no alineados con los ejes. Además, el entrenamiento incorpora una barrera logarítmica de acoplamiento entre canales xi. El resultado declarado es una perplejidad de validación de 9,04 en TinyStories, frente a 16,33 del variante isotrópico y por delante de las variantes no acotadas MLP (9,70) y SQ3 (10,90).

Es relevante ahora porque demuestra que un potencial estructuralmente acotado e interpretable puede superar a alternativas de potencial ilimitado en el mismo régimen de escala, algo que hasta esta versión no ocurría en la familia. El modelo es puramente de investigación, entrenado sobre un corpus sintético de cuentos infantiles, y no está pensado para uso en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM v2.1, modelo de lenguaje conservativo (energy-based) con potencial escalar estructurado, sin atención |
| Parametros totales | 26,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); no se especifican safetensors ni GGUF |
| Dimensión oculta | 256 |
| Capas | 8 |
| Canales de contexto xi | 4 |
| Registros de Fock | 16 |
| Centros atractores | 32 (un banco por horizonte temporal) |
| Rango de la corrección de precisión | 4 (bajo rango) |
| Dataset de entrenamiento | roneneldan/TinyStories |
| Pasos de entrenamiento | 20.000 |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo abandona el mecanismo de atención y el paradigma transformer. La generación se formula como un sistema dinámico conservativo: el estado se mueve por geodésicas riemannianas bajo un potencial escalar `V_theta` que actúa como campo de fuerza, con gradientes analíticos y memoria de inferencia constante. El potencial es una mezcla acotada de pozos gaussianos, con `V_theta` restringido por construcción al intervalo [-4, 0] y magnitud de fuerza limitada. Cada pozo se define mediante una precisión `Sigma_k^{-1} = diag(a_k) + B_k B_k^T`, donde la parte diagonal aporta la forma base y `B_k B_k^T` (rango 4) introduce la orientación elipsoidal. Los 32 centros atractores se organizan en bancos compartidos con un desplazamiento de código de profundidad aprendido por capa, lo que permite especialización por capa manteniendo interpretabilidad.

El entrenamiento se realizó sobre TinyStories durante 20.000 pasos con `prefix_causal_registers=True` desde el paso 0, de modo que el checkpoint no requirió reentrenamiento por fuga causal. Se añadió una barrera logarítmica de acoplamiento de Fock sobre las intensidades de acoplamiento entre canales xi, ausente en el hermano isotrópico. La model card declara que las pruebas de perturbación futura bit-exacta y las comprobaciones de perplejidad honesta frente a estándar pasaron limpiamente a lo largo del entrenamiento. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a narrativa sencilla y vocabulario infantil.
- Razonamiento de corto alcance dentro de la ventana de contexto efectiva del modelo (no especificada).
- Potencial acotado con gradientes analíticos, lo que permite inspeccionar las fuerzas que guían cada transición de token.
- Interpretabilidad estructural: 32 centros atractores explícitos, un banco por horizonte temporal, consultables directamente.
- Especialización por capa mediante código de profundidad aprendido sobre un banco compartido.
- Enrutamiento disperso y memoria de inferencia constante, independiente de la longitud de la secuencia.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Multilingüismo: no soportado; solo inglés.

## Casos de uso

- Investigación en modelos de lenguaje no transformer: sirve como referencia reproducible para estudiar si los potenciales acotados pueden competir con arquitecturas de atención a pequeña escala, gracias a su PPL de 9,04 y a su diseño estructuralmente inspeccionable.
- Estudio de interpretabilidad mecanicista: los 32 centros atractores y las precisiones elipsoidales permiten analizar qué regiones del espacio latente atraen cada token, algo imposible en un transformer opaco.
- Experimentos de dinámica conservativa: al tener gradientes analíticos y geodésicas riemannianas, es adecuado para validar integradores numéricos y estudiar estabilidad de trayectorias en modelos generativos.
- Generación de cuentos sintéticos para aumento de datos: entrenado sobre TinyStories, puede producir narrativas infantiles simples para pipelines de generación de datasets sintéticos de bajo coste.
- Docencia y divulgación: su tamaño de 26,6 M de parámetros y su formulación física (potencial, fuerza, lagrangiano) lo hacen útil para explicar modelos de energía frente a transformers en cursos de aprendizaje automático.
- Inferencia con memoria constante en entornos restringidos: la ausencia de atención y el coste de memoria fijo permiten desplegarlo en dispositivos con recursos muy limitados para pruebas de concepto, siempre que el dominio sea narrativa simple en inglés.
- Ablación controlada de componentes: al compartir andamiaje exacto con el hermano isotrópico, permite aislar el efecto de la corrección de bajo rango y del regularizador de acoplamiento en estudios comparativos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta | TinyStories | validation | Perplejidad | 9,04 |
| semsimula-fock-parflm-depthcond-vtheta (isotrópico) | TinyStories | validation | Perplejidad | 16,33 |
| semsimula-fock-parflm-structured-vtheta (SQ3) | TinyStories | validation | Perplejidad | 10,90 |
| semsimula-fock-parflm (MLP) | TinyStories | validation | Perplejidad | 9,70 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 26,6 M de parámetros (unos 106 MB de pesos) más el estado de inferencia; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; una RTX 3060, RTX 4060 o incluso una GTX 1650 permiten ejecutarlo. Para lotes grandes, una A100 o H100 no aportan ventaja relevante por el tamaño del modelo.
- Cabe en GPU consumer y en CPU: el modelo es ejecutable en CPU sin problemas de memoria, aunque la latencia dependerá de la implementación del integrador dinámico.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura personalizada, requiere el código del autor; no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, y no se publican pesos en GGUF.
- Latencia y throughput: no disponibles. La memoria de inferencia es constante por diseño, pero el coste por token depende de los pasos del integrador y no se documenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL TinyStories (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta | 26,6 M | No disponible | 9,04 | CC-BY-4.0 | Hugging Face |
| semsimula-fock-parflm-depthcond-vtheta | 18,2 M | No disponible | 16,33 | CC-BY-4.0 | Hugging Face |
| semsimula-fock-parflm-structured-vtheta | 18,2 M | No disponible | 10,90 | CC-BY-4.0 | Hugging Face |
| semsimula-fock-parflm (MLP) | 17,4 M | No disponible | 9,70 | CC-BY-4.0 | Hugging Face |

La comparación se limita a la propia familia porque no se dispone de datos de benchmarks de modelos externos en la información proporcionada. Frente a transformers convencionales de tamaño similar entrenados en TinyStories, no hay cifras publicadas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Entrenado exclusivamente con TinyStories, un corpus sintético de cuentos infantiles: el vocabulario, la sintaxis y los temas están severamente acotados y no generaliza a texto real.
- Solo inglés; no hay soporte multilingüe ni evaluación en otros idiomas.
- Riesgo elevado de alucinación fuera del dominio narrativo simple; no se han publicado evaluaciones de factualidad.
- Sesgos: no documentados por el autor, pero el corpus sintético puede arrastrar los sesgos de su generador.
- Longitud de contexto no especificada, lo que impide planificar su uso en tareas de contexto largo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación no hay garantías de calidad para producción.
- Arquitectura personalizada sin soporte en ecosistemas estándar (vLLM, llama.cpp, TGI), lo que limita el despliegue y obliga a usar el código del autor.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; la mejora frente a los baselines no ha sido replicada de forma independiente.
- No dispone de tool calling, agentes, visión ni audio; cualquier caso de uso que los requiera queda fuera de alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Hermano isotrópico: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta
- Variante SQ3 estructurada: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-structured-vtheta
- Baseline MLP: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
