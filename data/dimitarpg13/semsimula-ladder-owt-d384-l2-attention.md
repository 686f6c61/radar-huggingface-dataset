# dimitarpg13/semsimula-ladder-owt-d384-l2-attention

## Resumen

`semsimula-ladder-owt-d384-l2-attention` es un modelo de lenguaje experimental de tipo *energy-based* (basado en energía) desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: se trata de un modelo **Fock-PARFLM** (Partial Autoregressive Field Language Model) con "campo de intercambio" activado, sin atención en el sentido clásico, que formula la generación de texto como un sistema de mecánica lagrangiana con potencial escalar y registros virtuales. Es un modelo de investigación, no un modelo de producción.

Forma parte de una "escalera de mecanismos" (*mechanism ladder*) de Generation 2: cinco modelos entrenados con el mismo presupuesto de tokens (532,48 millones), mismo corpus (OpenWebText) y mismo tokenizador, que difieren exactamente en un mecanismo cada uno. Este brazo concreto es el que **elimina el transformer**, y sirve como control emparejado frente a un baseline GPT-2 de tamaño equivalente.

Tiene 384 dimensiones de modelo y 2 capas (d=384, L=2), y alcanza una perplejidad de validación de 63,51 frente a 49,81 del GPT-2 emparejado. La model card advierte explícitamente de que esta generación está **superada** (existe una Generation 3 con gradientes vivos que mejora sustancialmente los resultados) y de que las lecturas originales sobre el "precio" del mecanismo Fock han sido retiradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (Partial Autoregressive Field Language Model), modelo basado en energía con mecánica lagrangiana; no transformer, attention-free |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria: pytorch); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia **Fock-PARFLM**, una formulación no-transformer en la que el estado se organiza en un espacio de Fock con "registros virtuales", un "campo de intercambio" (*exchange field*) y un "canal inverso" (*reverse channel*). La generación se modela como un sistema físico conservativo con un potencial escalar Vφ y una fuerza de intercambio ξ. En este brazo concreto (`attention`), el campo de intercambio está activado y actúa como una suerte de atención enrutada por ξ, pero sin mecanismo de self-attention clásico.

El entrenamiento se realizó sobre **OpenWebText** con exactamente **532.480.000 tokens** (32.500 pasos × 32 × 512), idéntico para todos los brazos de la escalera, de modo que las diferencias de perplejidad aíslan mecanismos y no presupuestos de cómputo. No se indica en la información disponible el uso de RLHF, DPO ni instrucciones supervisadas.

Un detalle técnico crítico documentado en la model card: esta Generation 2 se entrenó con las fuentes de Vφ y ξ **desacopladas** (*detached*), lo que mantiene causal cada fuerza pero impide que el gradiente de la pérdida llegue a tokens anteriores a través de esos canales. La Generation 3 corrige esto con gradientes vivos y mejora la perplejidad de forma sustancial (por ejemplo, el brazo `attention_potential` pasa de 80,90 a 61,11, y el brazo `no-exchange` de 66,98 a 53,12).

## Capacidades

- Generación de texto autoregresiva en inglés, en modo *research*.
- Modelado de lenguaje a nivel de token con perplejidad medida sobre OpenWebText (validación, bloque de 512).
- Sirve como **control experimental** para ablaciones de mecanismos: comparar arquitecturas no-transformer frente a GPT-2 emparejado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo *thinking*.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- No es un modelo instruido: no se declara alineamiento ni formato de chat.

## Casos de uso

- **Investigación en arquitecturas alternativas al transformer**: usar este brazo como referencia controlada para medir el coste de eliminar la self-attention frente a un GPT-2 emparejado (49,81 → 63,51 PPL), manteniendo constante el presupuesto de tokens.
- **Ablaciones de mecanismos reproducibles**: la escalera de cinco brazos permite aislar por construcción el efecto del campo de intercambio, del mecanismo Fock y de la conservatividad, sin confundirlo con diferencias de entrenamiento.
- **Estudio de modelos basados en energía y física informada**: el modelo implementa un formalismo lagrangiano con potencial escalar, útil para validar si dichas formulaciones son competitivas en modelado de lenguaje.
- **Reproducción de experimentos pre-registrados**: la model card indica que las predicciones de ordenación se registraron antes de la ejecución; el modelo sirve para verificar o refutar esas predicciones.
- **Benchmark de perplejidad en OpenWebText**: evaluar en el split de validación con bloques de 512 tokens y comparar con las cifras publicadas de los otros brazos.
- **Base para experimentos de gradientes vivos**: al ser el control emparejado de Generation 2, permite comparar directamente con los modelos de Generation 3 que usan gradientes no desacoplados.
- **Docencia y divulgación**: ejemplo concreto de modelo de lenguaje no-transformer, attention-free, con licencia permisiva CC-BY-4.0.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validacion (bloque 512, settled) | OpenWebText (validation) | 63,51 |

Comparación dentro de la escalera Generation 2 (mismos 532,48 M tokens):

| Brazo | Mecanismo eliminado | PPL settled | vs GPT-2 |
|---|---|---:|---:|
| GPT-2 baseline emparejado | arquitectura de referencia | 49,81 | 1,000× |
| **Este modelo** (`attention`) | el transformer | 63,51 | 1,275× |
| `attention_potential` | parte no conservativa del campo de intercambio | 80,90 | 1,624× |
| `no-exchange` | el campo de intercambio | 66,98 | 1,345× |
| `none-norc` | el mecanismo Fock (ruta registro-a-token) | 87,93 | 1,765× |

Diferencias medidas entre brazos: GPT-2 → este modelo, +13,70 PPL (+27,5%); este modelo → `attention_potential`, +17,39 PPL (+27,4%); este modelo → `no-exchange`, +3,47 PPL (+5,5%). El autor advierte de que las lecturas de estas diferencias como "precio de la conservatividad" o "precio del mecanismo Fock" han sido retiradas tras detectar el problema de gradientes desacoplados.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; el repositorio ocupa 0,6 GB, por lo que la inferencia en fp32 cabe holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior).
- **GPU recomendadas**: no se especifican; por tamaño, cualquier GPU con al menos ~2-4 GB de VRAM libre es suficiente.
- **Consumer GPU**: sí, previsiblemente en GPUs de gama media y alta (RTX 20xx/30xx/40xx).
- **Opciones de despliegue**: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería declarada es PyTorch, y al ser una arquitectura no-transformer es improbable que funcione con los runners estándar sin código específico.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | PPL OpenWebText (val) | Licencia |
|---|---|---|---|---|---|
| **semsimula-ladder-owt-d384-l2-attention** | Fock-PARFLM, no transformer | no disponible (d=384, L=2) | no disponible (eval. 512) | 63,51 | CC-BY-4.0 |
| semsimula-ladder-owt-d384-l2-gpt2-matched | GPT-2 emparejado | no disponible | no disponible | 49,81 | no disponible |
| semsimula-ladder-owt-d384-l2-none | Fock-PARFLM sin campo de intercambio | no disponible | no disponible | 66,98 | CC-BY-4.0 |
| semsimula-ladder-owt-d384-l2-none-norc | Control solo conservativo | no disponible | no disponible | 87,93 | CC-BY-4.0 |

No se dispone de comparación con modelos externos de la misma categoría (no-transformer, energy-based) en la información proporcionada.

## Limitaciones y advertencias

- **Modelo superado**: la propia model card indica que esta Generation 2 está reemplazada por Generation 3 con gradientes vivos, que mejora la perplejidad de forma notable.
- **Gradientes desacoplados**: el entrenamiento desconecta las fuentes de Vφ y ξ, lo que impide que el gradiente llegue a tokens anteriores por esos canales; las conclusiones sobre el "coste" de los mecanismos están retiradas.
- **Solo inglés**: no se declara soporte multilingüe.
- **No instruido ni alineado**: no hay evidencia de RLHF, DPO ni formato de chat; no es adecuado para uso conversacional directo.
- **Riesgo de alucinación**: no evaluado en la información disponible; al ser un modelo de investigación de perplejidad alta (63,51), la coherencia a largo plazo es limitada.
- **Restricciones de licencia**: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es experimental y no se ofrece ninguna garantía.
- **Ecosistema**: al ser una arquitectura no-transformer, no es compatible con herramientas estándar (vLLM, llama.cpp, Ollama) sin implementación propia.
- **Datos no verificados**: el benchmark de perplejidad está marcado como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo `attention_potential`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo `no-exchange`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo `none-norc`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Baseline GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Sonda de ruta de gradiente (`attention_potential-rglive`): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Modelo Generation 3 (`attention_potential` live): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Modelo Generation 3 (`none` live): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Modelo Generation 3 (`none-norc` live): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Coleccion Generation 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre el problema de gradientes: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
