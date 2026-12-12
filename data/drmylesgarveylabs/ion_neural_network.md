# drmylesgarveylabs/ion_neural_network

## Resumen

NIRGEN (Neurotransmitter Ion Receptor Glial Endocannabinoid Network) es un framework de redes neuronales iónicas (Ionic Neural Networks, INN) de caracter biológicamente fundamentado, publicado por el autor drmylesgarveylabs. No se trata de un modelo de lenguaje ni de un transformer, sino de un paquete de Python (`nirgen`) que implementa una abstracción computacional alternativa al neurón artificial clásico: en lugar de la operación continua `y = σ(Wx + b)`, el cómputo se realiza mediante iones discretos, leyes de conservación de masa, límites geométricos de capacidad y señalización retrógrada local.

El repositorio de Hugging Face ocupa 0,6 GB y contiene el código y artefactos asociados al preprint depositado en Research Square (DOI 10.21203/rs.3.rs-10924281/v1). La propuesta del autor es que la abstracción de voltaje empleada desde McCulloch y Pitts (1943) descarta propiedades esenciales del cómputo neural real, y que un modelo basado en inventarios iónicos enteros y saturación de compartimentos puede reproducir fenómenos que la neurona estándar no captura.

La relevancia actual es fundamentalmente de investigación teórica: el autor afirma que una sola unidad NIRGEN resuelve XOR sin capa oculta mediante saturación de compartimentos, y que la conservación de masa se mantiene exacta (error 0) en todas las pasadas hacia delante. No hay evidencia de que el repositorio contenga pesos de un modelo entrenado a gran escala ni una pipeline de inferencia estándar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal iónica discreta (Ionic Neural Network); unidades con compartimentos intracelular/extracelular, receptores estequiométricos y vesículas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (el repositorio contiene paquete Python y artefactos; tamano del repo 0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura se describe como una red de unidades NIRGEN donde el cómputo avanza en pasos temporales discretos τ sujeto a cuatro principios: conservación de masa iónica total D invariante en el tiempo; límites geométricos duros de capacidad en los compartimentos intracelular y extracelular, fijados por el diámetro celular y el grosor de la hendidura sináptica; compuertas estequiométricas en las que los receptores exigen un número entero de ligandos antes de translocar un cuanto iónico entero, y las vesículas requieren superar un umbral de extrusión; y retroalimentación retrógrada local mediante endocannabinoides, donde la salida modula el inventario de receptores aguas arriba sin señal de error global.

Los parámetros entrenables son interpretados como cantidades físicas: inventarios de receptores (`r_l_i`) y pools de vesículas listas para liberar (`V_l_o`), no escalares abstractos. La unidad por defecto del ejemplo usa `d_endo=20` µm de diámetro somático, `cleft_nm=20` nm de grosor de hendidura perisináptica, dos parches de receptores de entrada y uno de vesículas de salida. No se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; el marco no parece orientado a entrenamiento sobre corpus lingüísticos. La innovación destacada es la sustitución de la no linealidad por activación mediante no linealidad emergente de la física de conservación y saturación.

## Capacidades

- Cómputo de funciones lógicas no lineales: el autor reporta resolución de XOR con una sola unidad y sin capa oculta, mediante saturación de compartimentos.
- Generación de relaciones entrada-salida no monótonas derivadas de la conservación de masa, no de funciones de activación diseñadas.
- Conservación exacta de masa iónica (error 0) en cada pasada hacia delante.
- Modelado de dinámica retrógrada local: la salida modifica inventarios de receptores aguas arriba sin pérdida global.
- Construcción, ajuste y prueba de modelos INN mediante el paquete `nirgen` (Python ≥ 3.9, NumPy ≥ 1.23, PyTorch ≥ 2.0).
- No se documentan capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en neurociencia computacional: permite simular unidades con inventarios iónicos finitos y comprobar si la saturación de compartimentos reproduce respuestas observadas experimentalmente, algo que la neurona de tasa no captura.
- Modelado de plasticidad local: la señalización retrógrada endocannabinoide implementada permite estudiar reglas de aprendizaje que no dependen de una señal de error global, útil para teorías de aprendizaje local en circuitos biológicos.
- Docencia y divulgación: el paquete ofrece un entorno ejecutable para ilustrar por qué la abstracción de voltaje omite propiedades del cómputo neural, con experimentos reproducibles sobre XOR y conservación de masa.
- Experimentación con no linealidades físicas: investigadores interesados en funciones de activación alternativas pueden usar la saturación por capacidad como mecanismo de no linealidad y compararlo con ReLU o sigmoide en tareas sintéticas.
- Pruebas de hipótesis sobre estequiometría: el modelo permite variar el número entero de ligandos por receptor y el umbral de extrusión vesicular para estudiar su efecto sobre la función de transferencia de la unidad.
- Reproducción de resultados del preprint: los tres experimentos descritos en la sección experimental pueden replicarse con el paquete instalado desde GitHub, lo que sirve como base para auditorías independientes del marco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona cualitativamente la resolución de XOR sin capa oculta y un error de conservación de masa de exactamente 0, pero no se proporcionan tablas con métricas comparativas (MMLU, HumanEval, GSM8K ni equivalentes), ni latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el marco no publica pesos de un modelo entrenado a gran escala.
- GPU recomendadas: no disponible. El paquete depende de PyTorch 2.0 o superior y puede ejecutarse en CPU para los experimentos descritos.
- Compatibilidad con GPU de consumo: no determinada en la información disponible; al tratarse de unidades pequeñas con parámetros interpretables como inventarios, los ejemplos del preprint probablemente se ejecutan en CPU.
- Opciones de despliegue: instalación vía `pip install git+https://github.com/drmylesgarveylabs/nirgen.git`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NIRGEN (ion_neural_network) | Red neuronal iónica discreta | no disponible | no aplica | GPL-3.0 | Hugging Face (repo 0,6 GB) y GitHub |
| Neuronas de Hodgkin-Huxley (simuladores tipo NEURON) | Modelo biofísico de conductancias | no aplica | no aplica | variable según implementación | Amplia, estándar en neurociencia |
| Redes neuronales estándar (MLP/CNN) | Transformer/feedforward continuo | variable | no aplica | variable | Universal |
| Modelos de lenguaje open source | Transformer decoder | miles de millones | miles de tokens | variable | Hugging Face |

La comparación directa con modelos de lenguaje no es pertinente: NIRGEN no es un modelo generativo ni un transformer. Frente a simuladores biofísicos clásicos como NEURON, la diferencia declarada es el uso de iones discretos con estequiometría entera y conservación exacta, en lugar de conductancias continuas. No se dispone de comparaciones cuantitativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- Ausencia total de datos de entrenamiento, dataset, número de tokens y metodología de ajuste en la información disponible.
- Los resultados reportados (XOR sin capa oculta, conservación exacta) son afirmaciones del autor en un preprint depositado en Research Square; no se aporta evidencia de revisión por pares en la información disponible.
- El repositorio registra 0 descargas, lo que limita la validación independiente y la reproducibilidad externa.
- Riesgo de interpretación excesiva: el marco se presenta como una ruptura con ochenta años de abstracción de voltaje, pero no se documenta su escalado a tareas de aprendizaje reales ni su comparación con arquitecturas estándar en dominios prácticos.
- Licencia GPL-3.0: impone obligaciones de copyleft sobre obras derivadas, lo que puede restringir su integración en productos propietarios; conviene revisar la compatibilidad antes de uso comercial.
- Idiomas soportados no disponibles; no hay evaluación multilingüe posible.
- No se documentan sesgos, riesgos de alucinación ni límites de contexto porque el artefacto no es un modelo generativo; cualquier uso en producción requeriría validación propia del código y de los supuestos físicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drmylesgarveylabs/ion_neural_network
- Preprint (Research Square): https://doi.org/10.21203/rs.3.rs-10924281/v1
- Repositorio GitHub del paquete: https://github.com/drmylesgarveylabs/nirgen
- Ensayo citado, Shadows of Consciousness: https://doi.org/10.5281/zenodo.22379848
- Python: https://www.python.org/
- PyTorch: https://pytorch.org/
- Licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0.html
