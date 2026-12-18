# mvdelibas/pickplace-bc-contact-leak

## Resumen

`mvdelibas/pickplace-bc-contact-leak` es un conjunto de nueve politicas de clonacion de comportamiento (behaviour cloning) para el entorno `pick-place-v3` de Meta-World, desarrolladas por el usuario mvdelibas. El objetivo no es tanto resolver la tarea como estudiar un fenomeno de confusion causal: cuando el estado incluye la fuerza del actuador de la pinza (que es un eco del comando de agarre anterior), la politica aprende a copiar su ultima accion y fracasa estrepitosamente.

Las politicas son pequenas redes (CNN con spatial softmax + MLP) que reciben un recorte de camara de 96x96 y un vector de estado, y producen una accion de 4 dimensiones (dx, dy, dz, apertura de pinza). El repositorio incluye tres variantes que difieren solo en el vector de estado: una con fuga de informacion (`leaky_state8`, 19% de exito), una con fuerzas de contacto (`fixed_state7`, 90%) y una sin contacto (`no_contact_state4`, 91%).

Es relevante como material didactico y de investigacion sobre variables espurias en aprendizaje por imitacion robotico, no como un modelo desplegable en produccion. Todo se ha evaluado unicamente en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con spatial softmax + MLP (politica de behaviour cloning) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC0-1.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint con claves `durum_boyut` y `agirlik`) |

## Arquitectura y entrenamiento

Cada politica es una red neuronal pequena compuesta por una CNN con spatial softmax sobre la imagen de camara (recorte de 96x96, 3 canales) concatenada con un vector de estado, seguida de un MLP que produce una accion de 4 dimensiones: `dx`, `dy`, `dz` y `kiskac` (apertura de pinza). El entrenamiento es de clonacion de comportamiento pura sobre el dataset `mvdelibas/pickplace-force-grip-contact-leak`, recogido en Meta-World con un brazo Sawyer simulado y una pinza comandada por fuerza con sensores de fuerza en las yemas de los dedos.

La innovacion tecnica del estudio es la comparacion controlada de tres variantes del vector de estado: `leaky_state8` (7 componentes mas la fuerza del actuador de la pinza), `fixed_state7` (posicion de la mano, apertura de pinza y tres fuerzas de contacto) y `no_contact_state4` (solo posicion y apertura). La fuerza del actuador es un eco del comando de agarre previo, por lo que la variante `leaky` aprende a copiar su ultima accion (confusion causal) y cae al 19% de exito. El codigo de la politica (`bc.py`) es PyTorch plano, no LeRobot.

## Capacidades

- Control de brazo robotico en simulacion para la tarea `pick-place-v3` de Meta-World: coger un disco y depositarlo en un objetivo.
- Entrada multimodal: imagen de camara (96x96) y vector de estado (4, 7 u 8 componentes segun variante).
- Salida de accion continua de 4 dimensiones (desplazamiento en x, y, z y apertura de pinza).
- Uso de fuerzas de contacto en las yemas como senal de estado en la variante `fixed_state7`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multilingues.
- No soporta agentes ni razonamiento multi-paso; es una politica reactiva de un solo paso.

## Casos de uso

- Estudio de confusion causal en aprendizaje por imitacion: usar las tres variantes para demostrar experimentalmente como una variable espuria (la fuerza del actuador) degrada el rendimiento del 90% al 19% en la misma tarea.
- Docencia en robotica y aprendizaje profundo: el repositorio ofrece un ejemplo minimo y reproducible de politica de behaviour cloning con codigo PyTorch plano (`bc.py`), util para practicas de laboratorio.
- Diseno de espacios de observacion: emplear la comparativa `fixed_state7` frente a `no_contact_state4` para decidir si merece la pena anadir sensores de fuerza tactil al estado en tareas de pick-and-place.
- Referencia de linea base en Meta-World: la variante `fixed_state7` (90% de exito en rango de entrenamiento) sirve como baseline para comparar politicas mas complejas en `pick-place-v3`.
- Generacion de datos sinteticos de contacto: el dataset asociado permite entrenar y evaluar variantes de politica con o sin senales de fuerza.
- Analisis de robustez de politicas: evaluar como cambia el exito al eliminar componentes del estado, para detectar dependencias no deseadas antes de pasar a robot real.

## Benchmarks y rendimiento

Resultados publicados en la model card (Meta-World `pick-place-v3`, rango de entrenamiento, 3 semillas x 50 episodios = 150 episodios, metrica: flag de exito de Meta-World):

| Variante | Estado | Exitos | Exito |
|---|---|---|---|
| `leaky_state8/` | mano, apertura de pinza, fuerzas de yema + fuerza del actuador | 29 / 150 | 19,3% |
| `fixed_state7/` | mano, apertura de pinza, fuerzas de yema | 135 / 150 | 90,0% |
| `no_contact_state4/` | mano, apertura de pinza | 136 / 150 | 90,7% |

No se han publicado resultados de benchmarks adicionales (por ejemplo, generalizacion fuera del rango de entrenamiento) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; la red es una CNN + MLP pequena sobre imagenes de 96x96, por lo que cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la practica, aunque no se publica una cifra exacta).
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente, e incluso CPU es viable para inferencia.
- Cabe en GPU consumer: si, en cualquier modelo (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch plano mediante `bc.py` del repositorio; no hay integracion con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. Se trata de un artefacto de investigacion especifico de un estudio de confusion causal en Meta-World, no de una familia de politicas con benchmarks publicos comparables.

## Limitaciones y advertencias

- La variante `leaky_state8` no debe usarse como politica operativa: la fuerza del actuador es un eco del comando previo y la politica aprende a copiar su ultima accion, con solo un 19% de exito.
- El repositorio es un artefacto de investigacion, no un modelo listo para produccion.
- Solo se ha evaluado en simulacion (Meta-World); no hay validacion en robot real.
- Los resultados corresponden al rango de entrenamiento; no se reporta generalizacion a otras condiciones.
- En esta tarea concreta, las fuerzas de contacto no aportan una mejora significativa (135/150 con contacto frente a 136/150 sin contacto).
- Licencia CC0-1.0: sin restricciones para uso comercial, pero sin garantias de ningun tipo.
- No aplica sesgo linguistico ni riesgo de alucinacion al no ser un modelo de lenguaje; el riesgo principal es de sobreajuste a variables espurias del estado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mvdelibas/pickplace-bc-contact-leak
- Dataset asociado: https://huggingface.co/datasets/mvdelibas/pickplace-force-grip-contact-leak
- Entorno Meta-World `pick-place-v3`: no se proporciona enlace en la informacion disponible.
- Paper o blog del estudio: no disponible.
