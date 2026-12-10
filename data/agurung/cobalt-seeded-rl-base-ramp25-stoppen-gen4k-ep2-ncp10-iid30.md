# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-iid30

## Resumen

El modelo `cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-iid30` es un checkpoint de aprendizaje por refuerzo (RL) publicado por el usuario agurung sobre la base de Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo entrenado desde cero, sino de un ajuste fino con GRPO (Group Relative Policy Optimization) mediante OpenRLHF, aplicado directamente sobre el modelo base sin una fase previa de SFT (supervised fine-tuning). El objetivo declarado es mejorar la capacidad de generación de código mediante una señal de recompensa binaria de corrección de programas.

El checkpoint se guardó en el paso global 16 de la ejecución de RL y el autor lo identifica como el mejor por pass@8 dentro de esa ejecución. El entrenamiento se realizó sobre un conjunto denominado "cobalt-train ≤2/64 frontier", compuesto por 1833 problemas de entrenamiento y 112 de validación, filtrados para incluir únicamente problemas que el modelo base resolvía como máximo en 2 de 64 muestras. Esto concentra el entrenamiento en casos difíciles.

Es relevante por dos motivos: por un lado, documenta una receta de RL sin KL penalty con penalizaciones anti-truncamiento (estilo ProRL y DAPO), que es un patrón de interés creciente en el ajuste de modelos para razonamiento y código; por otro, su carácter de experimento de investigación (12 descargas, sin licencia declarada) lo sitúa como material de estudio más que como modelo listo para producción. La arquitectura subyacente es la de Qwen3-4B, un transformer denso de 4.411 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Instruct-2507; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507: un transformer denso con 4.411 millones de parámetros. El autor no describe cambios estructurales, por lo que se asume que la topología, tokenizador y ventana de contexto son las del modelo original. El checkpoint se carga desde la revisión `main` del repositorio, con los pesos en la raíz.

El entrenamiento consistió en una ejecución de GRPO con OpenRLHF aplicada directamente sobre el modelo base, sin semilla de SFT. La señal de recompensa es binaria: 1.0 si el programa generado pasa los tests del problema y 0.0 en caso contrario. Se aplican dos mecanismos de forma del reward: una penalización de truncamiento estilo ProRL que asigna -1.0 a las muestras truncadas, y una penalización DAPO sobrelong que añade un castigo aditivo creciente hasta -0.25 en los últimos 1024 tokens antes del límite. La configuración incluye 8 muestras por prompt, batch de rollout y de entrenamiento de 128, un máximo de 4096 tokens nuevos por rollout, 2 episodios, learning rate de 1e-06 constante y ausencia de KL penalty. El conjunto de entrenamiento son 1833 problemas filtrados por dificultad (resueltos como máximo en 2 de 64 muestras por el modelo base) y la validación se hace con 112 problemas held-out muestreando a temperatura 1.0.

## Capacidades

- Generación de texto y código: capacidad principal, reforzada específicamente mediante RL sobre corrección de programas.
- Razonamiento multi-paso para resolución de problemas de programación, con hasta 4096 tokens nuevos por respuesta.
- Generación de código verificable: el entrenamiento optimiza directamente el paso de tests unitarios.
- Tool calling y function calling: no documentado en la model card; se heredaría, en su caso, del modelo base, pero no hay confirmación.
- Capacidades de agente: no documentadas.
- Capacidades multilingües: no documentadas; los idiomas no están declarados.
- Modo thinking: no documentado explícitamente en la model card; el modelo base Qwen3-Instruct-2507 emplea etiquetas think, pero el autor no confirma su conservación tras el RL.
- Visión y audio: no soportados (modelo de solo texto).

## Casos de uso

- Generación de código en pipelines de evaluación automática: el checkpoint está optimizado para producir programas que pasan tests, por lo que encaja en entornos donde la corrección se verifica automáticamente (por ejemplo, generación de parches con suite de tests asociada).
- Investigación en RL para código: sirve como punto de comparación reproducible de una receta GRPO concreta (sin KL, con penalizaciones ProRL y DAPO) frente al modelo base, útil para estudiar el efecto del RL directo sin SFT.
- Aumento de datos sintéticos de programación: puede generar soluciones candidatas para problemas difíciles que luego se filtran por ejecución, aprovechando el sesgo hacia código correcto que introduce el reward binario.
- Asistente de resolución de problemas algorítmicos: con 4096 tokens de generación, puede abordar problemas que requieren razonamiento y código intermedios, útil en entornos de formación o práctica.
- Reproducción de experimentos: el autor documenta la ejecución en Weights & Biases y la ruta del log local, lo que permite replicar o auditar la receta en un clúster propio.
- Servicio de inferencia experimental: se puede desplegar con vLLM mediante un único comando, lo que facilita pruebas de latencia y calidad en un entorno controlado antes de adoptar el modelo base.
- Base para posteriores ajustes: al ser un checkpoint intermedio (paso 16), puede servir como inicialización para continuar el RL o aplicar SFT específico de dominio.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor corresponden a la validación held-out del propio conjunto cobalt (112 problemas, 8 muestras por problema):

| Metrica | Valor |
|---|---|
| pass@1 (insesgado, media de fraccion correcta por problema) | 0.4102 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 1.0587 |
| eval_default_pass8 | 1.0587 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con el modelo base en esas suites. El valor de pass@8 superior a 1.0 indica que la métrica se calcula con un estimador agregado distinto del conteo binario habitual; el autor no detalla la fórmula.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 9 GB solo para pesos (4.411 millones de parámetros), más overhead de activaciones y caché KV; en la práctica, 12-16 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para servir con vLLM a concurrencia alta; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 de una sola instancia.
- GPU de consumo: cabe en GPUs de 16 GB o más en bf16 (por ejemplo, RTX 4080, RTX 4060 Ti 16 GB) y en GPUs de 8 GB con cuantización de 4 bits, siempre que se genere la cuantización por cuenta propia.
- Despliegue: vLLM (`vllm serve ... --revision main`), transformers con `AutoModelForCausalLM`, y previsiblemente llama.cpp/Ollama y TGI si se convierten los pesos, aunque no hay artefactos publicados.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-iid30 | 4.411 M | no disponible | RL GRPO sobre Qwen3-4B para código | no disponible | Hugging Face, 12 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4.411 M | no disponible en esta ficha | Instruct generalista con SFT y preferencias | Apache 2.0 (según el modelo base; no confirmado aquí) | Hugging Face, ampliamente distribuido |
| Qwen2.5-Coder-7B-Instruct | 7.600 M aprox. | 32.768 tokens (referencia habitual) | Especializado en código | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 15.700 M totales, 2.400 M activos | 128.000 tokens | MoE especializado en código | Licencia propia de DeepSeek | Hugging Face |

La comparación directa con el modelo base es la más relevante: este checkpoint parte de Qwen3-4B-Instruct-2507 y aplica RL sin SFT, por lo que su ventaja esperada se limita a los problemas del frente de dificultad usado en entrenamiento, no a capacidades generales. Frente a especialistas en código de mayor tamaño, el modelo es más pequeño y su licencia no está declarada, lo que supone una desventaja para adopción comercial.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue productivo.
- Checkpoint intermedio: corresponde al paso global 16 de una ejecución de RL, no a un modelo final pulido; puede presentar inestabilidades propias de un entrenamiento en curso.
- Entrenado sin SFT sobre el modelo base: el autor indica que el RL se aplicó directamente, lo que puede degradar capacidades generales no relacionadas con código respecto al modelo Instruct original.
- Dominio estrecho: el reward es exclusivamente corrección binaria de código sobre 1833 problemas filtrados por dificultad; el modelo puede sobreajustar a ese frente y no mejorar en otros tipos de tarea.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; el RL sobre código no reduce necesariamente las alucinaciones en texto libre.
- Idiomas y sesgos: no declarados ni evaluados por el autor; se desconocen sesgos conocidos más allá de los heredados del modelo base.
- Contexto no confirmado: la model card no especifica la ventana de contexto efectiva tras el ajuste; los 4096 tokens son el máximo de generación por rollout, no el contexto total.
- Métricas no estándar: pass@8 = 1.0587 no es un valor binario convencional; conviene interpretarlo con cautela y no compararlo directamente con cifras de otras publicaciones.
- Sin cuantizaciones oficiales ni artefactos GGUF: el despliegue en hardware limitado requiere conversión manual.
- Madurez baja: 12 descargas y 0 likes indican un artefacto de investigación sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-iid30
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, ejecución `seeded_rl_base_ramp25_stoppen_gen4k_ep2-ncp10-iid30` (el autor no facilita URL directa)
- Log local indicado por el autor: `experiments/cobalt_qwen3_4b_ft/rl_runs/qwen3_4b_instruct_2507_cobalt_v1/seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp10_iid30/openrlhf_train.log`
