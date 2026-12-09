# dimitarpg13/semsimula-fock-parflm-structured-vtheta

## Resumen

semsimula-fock-parflm-structured-vtheta es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del marco Semantic Simulation (SPLM). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar V_theta estructurado como una mezcla de 8 pozos cuadráticos diagonales (SQ3) y un potencial de pares V_phi implementado con MLP. Incorpora un mecanismo de registros de Fock (16 registros con disciplina de pila LIFO y canal inverso) que sustituye la atención por un enrutamiento disperso con memoria constante en inferencia.

El modelo resuelve un problema de investigación concreto: explorar alternativas no-transformer, sin atención y con gradientes analíticos, donde el potencial escalar es legible directamente de los parámetros (centros atractores explícitos) en lugar de requerir extracción por descenso de gradiente. Está entrenado únicamente sobre TinyStories, con 18.194.420 parámetros totales y un contexto efectivo ligado a los 16 registros de Fock más la ventana de tokens procesada por paso de integración.

Es relevante ahora por su transparencia metodológica: la model card documenta una auditoría causal que detectó y corrigió una fuga de información futura en el canal inverso de Fock (arquitectura con `prefix_causal_registers=True`), con verificación bit-exacta de que perturbar tokens posteriores a la posición t no altera los logits pasados (delta 0.0 en float64). El checkpoint publicado es la versión reentrenada sin fuga, con perplejidad de validación de 10.90 en TinyStories (SQ3, K=8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FockMultiXiPARFLM: modelo de lenguaje conservativo no-transformer, sin atencion, con potencial escalar estructurado (mezcla de 8 pozos cuadraticos diagonales, SQ3), potencial de pares MLP y registros de Fock |
| Parametros totales | 18.194.420 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana definida por 16 registros de Fock y pasos de integracion; no se declara un valor en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repo PyTorch, 0.4 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura sustituye la auto-atención por un esquema de registros de Fock: 16 registros con disciplina LIFO, un canal inverso y enrutamiento disperso, lo que produce memoria constante durante la inferencia. La dinámica del modelo se formula como un sistema conservativo con potencial escalar V_theta y potencial de pares V_phi. En esta variante SQ3, V_theta se reemplaza por una mezcla de K=8 pozos cuadráticos diagonales, lo que permite calcular la fuerza del potencial escalar de forma analítica, sin `torch.autograd.grad` y eliminando el grafo de segundo orden para ese componente. Los centros atractores mu_k(xi) son legibles directamente de los parámetros. El paisaje de V_theta resultante es el más comprimido de las tres arquitecturas de la familia (media 0.017, rango 16.0), ya que V_phi y los registros de Fock asumen la mayor parte del presupuesto de fuerza.

El entrenamiento se realizó sobre el dataset roneneldan/TinyStories durante 16.000 pasos, con checkpoints en 4k, 8k, 12k y 16k. La versión publicada incorpora la corrección de fuga causal (`prefix_causal_registers=True`): una auditoría posterior al entrenamiento detectó que el canal inverso mezclaba el contenido de cada token en un estado de registro global compartido por todas las posiciones del mismo paso de integración, filtrando información de tokens futuros hacia predicciones pasadas. El reentrenamiento con la corrección cuesta +0.54 PPL respecto a la arquitectura con fuga (10.36 PPL), un impuesto modesto comparado con el +3.51 nats observado en la variante a escala OpenWebText. La sonda de perturbación futura es bit-exacta (0.0 de cambio en logits pasados en float64) en los pasos 8.000 y 16.000, y la sonda arquitectónica determinista `eval_max_delta` es 0.0 en los cuatro checkpoints. No se documentan en la información disponible fases de RLHF, DPO ni composición detallada del corpus más allá de TinyStories.

## Capacidades

- Generación de texto en inglés, orientada a narrativa simple y vocabulario infantil (dominio TinyStories).
- Modelado de lenguaje causal con predicción autorregresiva token a token.
- Inferencia con memoria constante: el estado no crece con la longitud de la secuencia, gracias a los 16 registros de Fock y al enrutamiento disperso.
- Gradientes analíticos para el potencial escalar, lo que permite inspeccionar fuerzas y atractores sin diferenciación automática.
- Interpretabilidad estructural: los 8 centros atractores semánticos son legibles directamente de los pesos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe: no disponible; solo se declara inglés.
- No se declara soporte de cuantización ni de formatos de despliegue estándar (GGUF, etc.).

## Casos de uso

- Investigación en arquitecturas no-transformer: sirve como referencia reproducible para estudiar dinámicas conservativas, registros de Fock y enrutamiento disperso frente a atención, con checkpoints en cuatro puntos de entrenamiento y una auditoría causal documentada.
- Estudio de interpretabilidad mecanicista: al ser los centros atractores mu_k legibles directamente de los parámetros, se pueden analizar qué regiones semánticas captura cada pozo sin técnicas de extracción por gradiente.
- Experimentos de eficiencia en inferencia: la memoria constante permite procesar secuencias largas en dispositivos con VRAM limitada, útil para comparar curvas de coste frente a transformers de tamaño similar.
- Validación de metodologías de auditoría causal: el par de modelos con y sin fuga (10.36 vs 10.90 PPL) constituye un caso controlado para probar herramientas de detección de leakage en arquitecturas con estado compartido.
- Generación de cuentos sintéticos para aumento de datos: entrenado en TinyStories, puede producir narrativas simples en inglés para pipelines de datos sintéticos de bajo coste, siempre con revisión posterior.
- Docencia y divulgación: ejemplo didáctico de modelo de lenguaje formulado como sistema físico (lagrangiano, potencial escalar, geodésicas riemannianas) con métricas verificables y código PyTorch.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| TinyStories (validation) | Perplejidad (SQ3, K=8) | 10.90 | No (declarado por el autor) |
| TinyStories (validation) | Perplejidad, variante MLP de referencia | 9.70 | No (declarado por el autor) |
| TinyStories (validation) | Perplejidad, arquitectura con fuga (misma semilla, 16k pasos) | 10.36 | No (declarado por el autor) |

La brecha entre la variante estructurada y la línea base MLP honesta es de 1.20 PPL (12.4% de entropía cruzada excedente). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 18,2 millones de parámetros, los pesos en fp32 ocupan aproximadamente 73 MB y en fp16 unos 36 MB; el resto del consumo depende del estado de los 16 registros de Fock y del grafo de integración.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre debería bastar para inferencia en fp32; no se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060 en adelante), aunque el dato no está confirmado por el autor.
- Opciones de despliegue: solo se declara PyTorch como librería. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura no-transformer, es improbable que esos motores la soporten sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad TinyStories | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm-structured-vtheta (SQ3) | 18.194.420 | no disponible | 10.90 | cc-by-4.0 | Hugging Face |
| semsimula-fock-parflm (MLP V_theta) | 17.407.980 | no disponible | 9.70 | no disponible en la informacion | Hugging Face |
| semsimula-parflm | no disponible | no disponible | no disponible (brecha de 0.17 PPL frente a su linea base) | no disponible en la informacion | Hugging Face |

Las tres variantes pertenecen a la misma familia SPLM y comparten el mecanismo de registros de Fock; la comparativa se limita a perplejidad en TinyStories. No se dispone de datos para comparar con transformers de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: entrenado exclusivamente en TinyStories, con vocabulario y estructuras narrativas muy limitadas; no es adecuado para producción general.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Riesgo alto de alucinación y de generar texto incoherente fuera del dominio de cuentos infantiles.
- Historial de fuga causal: la arquitectura original filtraba información futura en el canal inverso; el checkpoint publicado está corregido y verificado, pero variantes derivadas o forks podrían no estarlo.
- La perplejidad declarada (10.90) no está verificada de forma independiente (`verified: false`).
- No se documentan sesgos específicos, pero el corpus TinyStories condiciona fuertemente el estilo y el contenido generado.
- Licencia CC BY 4.0: permite uso comercial con atribución, sin garantías; conviene revisar los términos exactos antes de integrarlo en un producto.
- No hay soporte documentado de cuantización, tool calling ni motores de inferencia estándar, lo que complica el despliegue en infraestructura convencional.
- La longitud de contexto efectiva no está cuantificada en tokens, lo que dificulta planificar casos de uso con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-structured-vtheta
- Variante MLP de referencia: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Auditoría de fuga causal (nota companion): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Fock-PARFLM_Causal_Leak_Audit_Results.md
- Verificación de la corrección en este repositorio: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-structured-vtheta/blob/main/causal_leak_fix_verification.md
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
