# Ishtiaqdev/Rocket-Launch-and-Landing

## Resumen
Rocket Launch and Landing es un par de redes neuronales (no un modelo de lenguaje) publicadas por Ishtiaqdev que pilotan una mision completa de cohete tipo Falcon 9 en simulacion: una red controla el lanzamiento y el aterrizaje del propulsor y otra lleva la segunda etapa a orbita. Desarrollado por Ishtiaq Ahmed, el sistema decide de forma autonoma encendido y apagado de motores, empuje, direccion, separacion de etapas y aterrizaje, sin guiado scriptado ni controlador de respaldo.

El problema que resuelve es el de la politica de control de vuelo en un entorno simulado con incertidumbre (viento, empuje, resistencia, masa del propulsor y carga util variables en cada vuelo). Es relevante porque demuestra que dos perceptrones multicapa pequenos, entrenados mediante imitation learning con DAgger sobre un controlador clasico como profesor, son suficientes para completar misiones enteras y recuperarse de fallos forzados de motor.

Arquitectura: dos MLP con activacion SiLU. La red del propulsor tiene 4 capas de 384 neuronas, 52 entradas y 9 salidas; la de la etapa superior tiene 3 capas de 128 neuronas, 26 entradas y 7 salidas. El repositorio ocupa 0.0 GB y los pesos se distribuyen en formato safetensors, con una copia de los mismos pesos en JavaScript para el simulador de navegador.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Dos MLP con activacion SiLU: red del propulsor de 4 capas de 384 (52 entradas, 9 salidas) y red de etapa superior de 3 capas de 128 (26 entradas, 7 salidas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (pesos en safetensors y en JavaScript) |
| Idiomas soportados | ingles (segun la model card; no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`booster.safetensors`, `upper.safetensors`) y `flight-policy.js` para el simulador de navegador |

## Arquitectura y entrenamiento
El sistema se compone de dos redes MLP independientes que se reparten la mision. La red del propulsor vuela el cohete completo durante el lanzamiento y despues el propulsor de retorno; a partir de su salida se derivan la direccion de empuje (vector de 3 componentes normalizado), el estrangulamiento (valor acotado a 0-1), la seleccion de motores entre {0, 1, 3, 9}, y la decision booleana de separacion de etapas. La red de la etapa superior vuela esta hasta orbita. Las entradas se construyen con las funciones `boosterFeatures` y `upperFeatures` de `frontend/index.html`, y la inferencia aplica normalizacion con media y desviacion almacenadas en los propios safetensors.

El entrenamiento es de imitation learning con DAgger (Dataset Aggregation): un controlador clasico actua como profesor, planifica el resto del vuelo y proporciona la accion correcta para cada estado; la red vuela, el profesor corrige los estados realmente alcanzados y la red se reentrena. Los datos son exclusivamente vuelos simulados. Como ajuste destacado, el autor elimino 278.423 ejemplos con comandos de motor erroneos del profesor y anadio fallos de motor al entrenamiento, lo que elimino los ultimos accidentes (aproximadamente 1 de cada 1.000 vuelos). El profesor no forma parte del vuelo en inferencia. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Control autonomo de lanzamiento, ascenso, boostback burn, aterrizaje y separacion de etapas en simulacion.
- Gestion de motores: encendido, apagado, seleccion de configuracion (0, 1, 3 o 9 motores) y estrangulamiento entre 0 y 1.
- Orientacion de empuje en tres ejes (este, norte, arriba).
- Vuelo de la etapa superior hasta orbita mediante red separada.
- Tolerancia a incertidumbre aleatoria por vuelo: viento, empuje (+/-1 %), resistencia (+/-5 %), masa del propulsor (+/-300 kg) y carga util (+/-1.000 kg).
- Recuperacion ante fallos forzados de motor: 399 de 400 aterrizajes correctos.
- Inferencia en Python con PyTorch y safetensors, y en navegador mediante `flight-policy.js`.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes multi-paso en el sentido habitual de los LLM.

## Casos de uso
- Validacion de politicas de control aeroespacial en laboratorio: usar las dos redes como referencia en un banco de simulacion para comparar contra controladores clasicos (por ejemplo, comparando tasa de exito y precision de aterrizaje con el controlador profesor).
- Recuperacion ante fallos de motor en simulacion: la red tolera un fallo forzado con 399 de 400 aterrizajes, lo que la hace util para estudiar estrategias de redundancia y reinicio de motores en misiones GNC.
- Demostracion educativa de imitation learning con DAgger: el repositorio incluye un simulador web en JavaScript y estados de ejemplo (`examples/states.json`) con cuatro momentos reales de vuelo, lo que permite explicar el bucle de entrenamiento con inferencias reproducibles sin GPU.
- Evaluacion de robustez en condiciones inciertas: el modelo se somete a perturbaciones de empuje, resistencia, masa y viento en 1.300 misiones reservadas; sirve como banco de pruebas para medir sensibilidad a parametros de la envolvente.
- Prototipado rapido en navegador: `flight-policy.js` replica los mismos pesos para simulador 3D en el navegador con Node.js 22 o superior, util para demostraciones interactivas y presentaciones tecnicas.
- Investigacion sobre minimizacion de redes para control: dos MLP pequenos (384x4 y 128x3) son un caso de estudio de cuanto de compacto puede ser un controlador neural que sustituye a un guiado clasico.
- Generacion de datos sinteticos de vuelo: ejecutar las redes en el simulador para producir trayectorias etiquetadas y ampliar conjuntos de entrenamiento de otros controladores.

## Benchmarks y rendimiento
Datos declarados por el autor del modelo en el model-index (`Rocket Mission Lab`), con intervalos de Wilson al 95 %; todos marcados como `verified: false`.

| Test | Resultado |
|---|---|
| Misiones completadas en 1.300 misiones reservadas (nunca vistas en entrenamiento) | 100 % (1.300 de 1.300) [99,7, 100 %] |
| Aterrizajes tras fallo forzado de motor en 400 vuelos | 99,75 % (399 de 400) [98,6, 100 %]; red anterior: 25 de 400 |
| Vuelo por defecto, toma de contacto | 1,44 m/s, 1,4 m del centro de la plataforma |

Definicion de exito: la carga util alcanza orbita y el propulsor aterriza verticalmente en la plataforma a menos de 3 m/s.

## Requisitos de hardware
- VRAM estimada: no disponible con precision; por el tamano de las redes (MLP de 4x384 y 3x128) la inferencia cabe con holgura en cualquier GPU, y en CPU con latencia muy baja.
- GPU recomendadas: cualquiera; el autor entreno en una RTX 5070 Ti (una sola PC). No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en cualquier RTX o integrada moderna; tambien en CPU.
- Opciones de despliegue: PyTorch + safetensors (`pip install torch safetensors numpy huggingface_hub`), inferencia en JavaScript con `flight-policy.js`, y simulador 3D en navegador con Node.js 22 o superior (`npm ci && npm run dev`). No se documenta soporte en vLLM, llama.cpp ni Ollama, al no ser un LLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No hay modelos comparables especificados en la informacion proporcionada; se indica "no disponible". Como referencia interna, el propio autor menciona una version anterior de la red con 25 de 400 aterrizajes correctos tras fallo de motor, frente a los 399 de 400 de la version publicada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rocket Launch and Landing (booster + upper) | no disponible | no aplica | 100 % en 1.300 misiones; 99,75 % tras fallo de motor | MIT | Hugging Face + codigo publico |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Estudio de simulacion, no software de vuelo: el vehiculo se construye con datos publicos y no tiene relacion con SpaceX.
- Modelo dinamico simplificado: giro con tasa limitada, sin chapoteo de combustible, flexion estructural ni carga termica.
- La tasa de exito solo es valida dentro de los rangos de viento, empuje, resistencia y masa declarados; fuera de ellos no hay garantia.
- Resultados no verificados (`verified: false` en el model-index): proceden de pruebas del propio autor en su simulador (`Rocket Mission Lab`), no de evaluaciones independientes.
- No es un LLM: no ofrece generacion de texto, codigo, tool calling, modo de razonamiento ni multilingue; los tags de idioma se refieren a la documentacion.
- Sesgos conocidos: no disponibles; el riesgo de alucinacion no aplica en el sentido de un modelo de lenguaje, pero si la posibilidad de acciones fuera de la envolvente de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Ishtiaqdev/Rocket-Launch-and-Landing
- Estudio de caso y video de entrenamiento: https://ishtiaqahmed-portfolio.vercel.app/work/rocket-mission-lab
- Codigo y simulador: https://github.com/ishtiaq-ahmed-dev/rocket-mission-lab
- Notas de entrenamiento: https://github.com/ishtiaq-ahmed-dev/rocket-mission-lab/blob/master/docs/FLIGHT-POLICY.md
- Features de entrada: https://github.com/ishtiaq-ahmed-dev/rocket-mission-lab/blob/master/frontend/index.html
- Todos los modelos del autor: https://huggingface.co/Ishtiaqdev/models
- Portfolio: https://ishtiaqahmed-portfolio.vercel.app
- GitHub del autor: https://github.com/ishtiaq-ahmed-dev
- LinkedIn: https://www.linkedin.com/in/ishtiaq-ahmed-90a70b35a
- X: https://x.com/ishtiaqahmeddev
