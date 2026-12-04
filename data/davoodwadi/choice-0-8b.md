# davoodwadi/choice-0.8b

## Resumen

CHOICE-0.8B es un modelo de decisión de pesos abiertos disenado para simular elecciones humanas en encuestas de conjoint, experimentos de elección discreta y tareas de preferencia estructurada. Lo desarrolla Davood Wadi y se publica junto al artículo "Training Decision Models for Simulating Human Respondents" (Wadi y Ma, 2026). A diferencia de un LLM generativo, el modelo puntúa todas las opciones presentadas en un único forward pass y devuelve probabilidades de elección condicionales exactas sobre conjuntos de opciones de tamano arbitrario, sin muestreo Monte Carlo ni rechazos de seguridad.

El modelo se inicializa desde `jaredpalmer/kev-0.8b`, que envuelve el backbone `Qwen/Qwen3.5-0.8B-Base` con una cabeza de lectura pointer query-key, y se entrena mediante entropía cruzada a nivel de respondiente sobre 169.927 tareas de elección humana agrupadas de ocho estudios empíricos. Forma parte de una familia de tres tamanos (0.8B, 4B y 9B) y está pensado para investigadores de marketing y ciencias sociales que necesitan generar respondientes sintéticos reproducibles y calibrados.

Su relevancia actual radica en que ofrece una alternativa determinista y ligera a los LLM generativos para modelado de elección: elimina la varianza del muestreo y las alucinaciones típicas de la generación de texto, y produce distribuciones de probabilidad normalizadas directamente utilizables en análisis de cuota de mercado o simulaciones de política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-0.8B-Base con cabeza pointer query-key (head_dim = 256) y adaptador LoRA |
| Parametros totales | no disponible (backbone de 0.8B; adaptador LoRA r = 128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint nativo en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint PEFT/kev con adaptador y cabeza pointer) |

## Arquitectura y entrenamiento

El modelo parte del backbone denso `Qwen/Qwen3.5-0.8B-Base` (revision `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68`), cargado en bfloat16, e incorpora una cabeza de lectura pointer query-key con `head_dim = 256` que opera sobre los tokens `<decide>` y de fin de opción `</opt>`. Sobre todas las proyecciones de atención, MLP y las proyecciones lineales Gated DeltaNet se aplica un adaptador LoRA de rango r = 128 con escalado alpha = 128 (ratio 1) y dropout 0.05. La inicialización proviene de `jaredpalmer/kev-0.8b@bf75a6a8848ea6960ff2ed108d9ed44c2941174f`.

El entrenamiento usa entropía cruzada a nivel de respondiente sobre 169.927 tareas de elección de 29.896 respondientes, agregadas de ocho estudios empíricos (Electricity, Drones, Consumer rights, AI & offshoring, Vaccine incentives, Vaccine attributes, Food labels y Vending choice), con entre 2 y 16 opciones por tarea y 14 variantes de tarea. Los conjuntos Flights y EV adoption se reservaron exclusivamente para selección de checkpoint. La optimización empleó AdamW (beta1 = 0.9, beta2 = 0.999, epsilon = 1e-8), learning rate pico de 5e-5, schedule OneCycle cosine con 10 % de warmup, weight decay 0.01, clipping de norma de gradiente 1.0, mini-batches de hasta 40 tareas de una misma variante, 3 épocas (12.765 pasos) y semilla 42. El checkpoint seleccionado es el paso 6.400 (época 1.50), elegido por la menor entropía cruzada normalizada por azar (nCE) promediada en Flights y EV adoption, evaluada cada 256 pasos.

## Capacidades

- Modelado de elección discreta: calcula probabilidades condicionales exactas sobre conjuntos de opciones de tamano arbitrario en un solo forward pass.
- Simulación de respondientes sintéticos para encuestas de conjoint y experimentos de elección.
- Puntuación de opciones estructuradas con atributos múltiples (por ejemplo, aerolínea, combustible, equipaje, espacio, asiento y precio).
- Salida de distribuciones normalizadas (suman 1.0) sin muestreo Monte Carlo.
- Sin rechazos de seguridad ni generación de texto libre: es un modelo de decisión, no un LLM conversacional.
- Soporte de múltiples variantes de tarea (14 variantes sobre 8 estudios).
- Ejecución en CUDA, CPU y Apple Silicon (MLX) mediante la librería `kev`.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento multi-paso.

## Casos de uso

- Simulación de cuota de mercado: dado un conjunto de productos con atributos y precios, el modelo devuelve la probabilidad de elección de cada uno, permitiendo estimar cuotas relativas antes de lanzar un producto.
- Diseño de encuestas de conjoint: generación de respondientes sintéticos calibrados para pre-testear disenos experimentales y reducir el coste del trabajo de campo.
- Análisis de política pública: evaluación de la aceptación esperada de incentivos (por ejemplo, vacunación o adopción de vehículo eléctrico) modelando elecciones entre alternativas con atributos de política.
- Investigación académica en ciencias sociales: replicación y extensión de estudios de elección discreta con un modelo determinista y reproducible que elimina la varianza del muestreo.
- Precios y empaquetado: estimación de la sensibilidad al precio y a atributos de producto (equipaje, espacio, asiento) en escenarios de transporte o retail.
- Etiquetado de alimentos y elección de menús: predicción de elecciones entre alternativas con atributos nutricionales o de etiquetado.
- Evaluación de escenarios contrafactuales: comparación de conjuntos de opciones alternativos sin reentrenar, gracias a la puntuación en un único forward pass.

## Benchmarks y rendimiento

La model card menciona diagnósticos de validación sobre `Flights` y `EV adoption` (métricas de entropía cruzada normalizada por azar, nCE) usados para la selección de checkpoint, pero el contenido proporcionado se interrumpe antes de incluir los valores numéricos. No se han publicado resultados de benchmarks cuantitativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0.4 GB; el backbone de 0.8B en bfloat16 requiere aproximadamente 1,6 GB de pesos más overhead, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: librería `kev` (instalable desde GitHub) con soporte para CUDA, CPU y Apple Silicon (MLX). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHOICE-0.8B | 0.8B (backbone) + LoRA | no disponible | Elección discreta / conjoint | apache-2.0 | Hugging Face |
| CHOICE-4B | 4B (backbone) + LoRA | no disponible | Elección discreta / conjoint | no disponible | Hugging Face |
| CHOICE-9B | 9B (backbone) + LoRA | no disponible | Elección discreta / conjoint | no disponible | Hugging Face |
| KEV-0.8B | 0.8B (backbone) | no disponible | Representación de preferencias | no disponible | Hugging Face |

Las alternativas comparables dentro de la misma categoría son las otras variantes de la familia CHOICE y el modelo base KEV del que se inicializa. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Contaminación de benchmarks: no debe evaluarse CHOICE-0.8B sobre ninguno de los ocho conjuntos de entrenamiento (Electricity, Drones, Consumer rights, AI & offshoring, Vaccine incentives, Vaccine attributes, Food labels, Vending choice) como test no visto.
- Es un modelo de decisión, no un LLM generativo: no produce texto libre ni admite tool calling, agentes o razonamiento multi-paso.
- Sesgos: al entrenarse sobre estudios empíricos concretos, puede heredar sesgos de las poblaciones y contextos de esos estudios; no se documentan análisis de sesgo en la informacion disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de los estudios de entrenamiento.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia de los datos de entrenamiento subyacentes, que no se redistribuyen.
- Requiere la librería `kev` y el formato de checkpoint nativo; no es directamente compatible con stacks estándar de transformers sin adaptación.
- El checkpoint seleccionado se eligió con solo dos conjuntos de validación (Flights y EV adoption), lo que puede limitar la generalización a otros dominios.

## Enlaces

- [Hugging Face: davoodwadi/choice-0.8b](https://huggingface.co/davoodwadi/choice-0.8b)
- [Paper (arXiv)](https://arxiv.org/abs/2611.31613)
- [Hugging Face Paper](https://huggingface.co/papers/2611.31613)
- [Colección CHOICE](https://huggingface.co/collections/davoodwadi/choice-decision-models-6b11ddb87d6ceedd5d080d80)
- [Pipeline de datos (GitHub)](https://github.com/davoodwadi/sim-respondents-data)
- [Librería kev (GitHub)](https://github.com/jaredpalmer/kev)
- [Modelo base Qwen/Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base)
- [Inicialización jaredpalmer/kev-0.8b](https://huggingface.co/jaredpalmer/kev-0.8b)
- [Variante davoodwadi/choice-4b](https://huggingface.co/davoodwadi/choice-4b)
- [Variante davoodwadi/choice-9b](https://huggingface.co/davoodwadi/choice-9b)
