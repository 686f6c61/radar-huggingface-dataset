# AI999X/chemical-engineering-ai999x

## Resumen
`chemical-engineering-ai999x` es un modelo de tipo solucionador especializado en ingenieria quimica, desarrollado por AI999X y publicado en Hugging Face bajo el pipeline de question-answering. Cubre 92 calculos repartidos en 11 temas: balances de materia y energia, diseno de reactores (CSTR, PFR), separaciones (destilacion con McCabe-Thiele, absorcion, extraccion liquida, flash), fenomenos de transporte, control de procesos (PID, estabilidad en lazo cerrado), fundamentos de petroleo y yacimientos (curvas de declive, flujo radial de Darcy) y termodinamica (coeficientes de actividad, ecuaciones de estado, virial de Pitzer-Abbott).

El modelo no se distribuye como pesos neuronales clasicos (safetensors/GGUF), sino como un motor compilado con cuatro formas de uso: aplicacion de escritorio (Windows y Linux), linea de comandos (`chemical-engineering`), navegador y paquete de Python (`pip install chemical-engineering-ai999x`). Todo se ejecuta en local y de forma offline. El autor lo presenta como un sistema de "cero alucinacion": cada calculo devuelve formula, pasos y unidades, y ante una entrada faltante o fuera de rango ofrece una explicacion textual en lugar de un numero.

Su relevancia actual reside en el enfoque de "solucionador determinista" frente a los LLM generativos: en lugar de predecir texto plausible, ejecuta un motor de calculo reutilizable en entornos docentes y de ingenieria donde la trazabilidad del resultado importa mas que la fluidez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de calculo compilado con interfaz de preguntas y respuestas; no se describe una arquitectura de red neuronal (transformer, MoE o SSM) en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y el repo pesa 0.0 GB) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; se distribuye como binarios compilados (Windows x86_64, Linux x86_64) y build en Python puro; no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento
La informacion disponible no describe una arquitectura de red neuronal ni un proceso de entrenamiento con tokens y dataset. El sistema se presenta como un motor de calculo compilado que implementa 92 formulas de ingenieria quimica en 11 temas, con ejemplos resueltos, unidades y validacion de entradas fuera de rango. El autor lo distribuye en cuatro interfaces: app de escritorio, CLI, navegador y libreria de Python.

El repositorio de Hugging Face pesa 0.0 GB y la inferencia se marca como `inference: false`, lo que sugiere que no se exponen pesos dentro del propio repo, sino referencias a binarios externos. La evalucion declarada por el autor se basa en un conjunto de 611 preguntas documentadas con respuestas "golden" ejecutadas en Windows y Linux con Python 3.10 a 3.14. No se han publicado detalles sobre RLHF, DPO u otras tecnicas de ajuste.

## Capacidades
- Calculos de diseno de reactores: volumen de CSTR para una conversion dada (modelo de primer orden), reactor de flujo piston (PFR) y otros casos.
- Separaciones: destilacion por McCabe-Thiele, absorcion, extraccion liquida, calculos de flash y temperatura de burbuja por ley de Raoult.
- Balances de materia y energia, incluida combustion con exceso de aire (requerimiento de aire y composicion de gases de combustion).
- Termodinamica: coeficientes de actividad y ecuaciones de estado, incluyendo la ecuacion virial con correlacion de Pitzer-Abbott.
- Control de procesos: PID y estabilidad de lazo cerrado de un proceso con control proporcional (polos de lazo cerrado).
- Ingenieria de petroleo y yacimientos: flujo radial estacionario de petroleo a un pozo (Darcy) e indice de productividad, curvas de declive.
- Calculo de NPSH disponible y escalado de costes de equipos con exponentes de capacidad e indices de coste.
- Resolucion paso a paso con formula, pasos intermedios y unidades explicitas (orientado a ayuda con ejercicios).
- Modo offline y ejecucion local en el equipo del usuario.
- Devolucion de explicaciones textuales cuando falta una entrada o esta fuera de rango, en lugar de inventar un resultado.
- Generacion de escenas y graficas en la app de escritorio derivadas del calculo resuelto.
- No se describen capacidades de generacion de texto libre, codigo, matematicas generales, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso
- Apoyo a estudiantes en asignaturas de operaciones unitarias: el modelo resuelve ejercicios de McCabe-Thiele, flash y absorcion mostrando formula, pasos y unidades, lo que permite comparar el desarrollo propio con la solucion guiada.
- Verificacion rapida de balances de materia y energia en una planta piloto: dado un conjunto de corrientes y condiciones de entrada, el motor devuelve el balance y los resultados en unidades coherentes sin conexion a internet.
- Diseno preliminar de reactores: calculo del volumen de CSTR necesario para alcanzar una conversion objetivo en una cinetica de primer orden, util para iterar rapidamente sobre parametros de diseno.
- Simulacion basica de combustión con exceso de aire: calculo del aire requerido y de la composicion de gases de combustion para evaluar hornos y calderas en una fase de anteproyecto.
- Dimensionado preliminar de bombas: calculo de NPSH disponible en una linea de succion para comprobar margen frente a la presion de vapor del fluido.
- Analisis de estabilidad de lazos de control: evaluar los polos de lazo cerrado de un proceso con control proporcional antes de sintonizar un PID en planta.
- Estimacion de costes de equipos: escalado de costes con exponente de capacidad e indices de coste para presupuestos preliminares.
- Estimacion de productividad en yacimientos: calculo de flujo radial de Darcy e indice de productividad para evaluar caudales de un pozo.
- Integracion en cuadernos y scripts de ingenieria: el paquete de Python permite invocar los 92 calculos desde pipelines internos de analisis o docencia automatizada.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index de la model card:

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Question answering (ingenieria quimica) | Golden answers (611 preguntas documentadas, Windows y Linux, Python 3.10-3.14) | accuracy | 1.0 ("identical on every platform") | No |

No se han publicado resultados de benchmarks en la informacion disponible para tareas comparables con modelos generativos (MMLU, HumanEval, GSM8K u otros). El dato de accuracy 1.0 corresponde a un conjunto interno del autor y no ha sido verificado de forma independiente.

## Requisitos de hardware
- VRAM estimada: no aplica; no se distribuyen pesos neuronales y no hay modelo de lenguajes que cargue en GPU.
- GPU recomendadas: no se requiere GPU; todo el calculo es CPU.
- Cabe en cualquier equipo consumer: el motor compilado corre en Windows y Linux x86_64; en macOS y ARM se instala un build en Python puro con las mismas respuestas.
- Opciones de despliegue: aplicacion de escritorio, CLI `chemical-engineering`, version en navegador y paquete de Python (`pip install chemical-engineering-ai999x`, Python 3.10+).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se ha identificado en la informacion disponible un modelo comparable de la misma categoria (solucionadores deterministas de ingenieria quimica empaquetados como modelo de Hugging Face). Se puede comparar conceptualmente con:

| Alternativa | Tipo | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|
| chemical-engineering-ai999x | Motor de calculo offline | 92 calculos en 11 temas | Apache 2.0 | Hugging Face, app, CLI, Python, navegador |
| LLM generativos de proposito general (p. ej. modelos de chat de 7B-70B) | Transformer generativo | Amplio, pero sin garantia de correccion numerica | Variada | Amplia |
| Simuladores de proceso comerciales (p. ej. DWSIM, Aspen) | Simulacion numerica | Flujos rigurosos, no respuestas autocontenidas | Propietaria (Aspen) / libre (DWSIM) | Amplia |

La comparativa cuantitativa con modelos concretos del catalogo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo no es un LLM de proposito general: no se describen pesos neuronales, contexto ni generacion libre; su uso debe restringirse a los 92 calculos soportados.
- La cobertura es limitada a las formulas implementadas; consultas fuera de ese conjunto no estan soportadas.
- El resultado de accuracy 1.0 es autoinformado sobre un conjunto interno de 611 preguntas y no ha sido verificado de forma independiente.
- Solo soporta ingles (`language: en`); no se menciona soporte multilingual.
- No se declaran sesgos, pero al tratarse de formulas deterministas los sesgos serian los de las correlaciones y constantes utilizadas (por ejemplo, raquitismo de la ley de Raoult, rangos de validez de la ecuacion virial).
- El riesgo de alucinacion se presenta como nulo en los calculos validados, aunque el propio autor contempla entradas fuera de rango devolviendo texto explicativo; conviene revisar esas salidas.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; queda excluida garantia de idoneidad para procesos reales.
- Para produccion en planta, los resultados del motor no sustituyen la validacion de un ingeniero con simuladores rigurosos; la informacion no documenta rangos de validez por calculo.
- El repositorio de Hugging Face tiene 0.0 GB y `inference: false`: la distribucion se hace a traves de binarios externos en GitHub y del CDN del autor, lo que supone un punto de dependencia en la cadena de suministro.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AI999X/chemical-engineering-ai999x
- Pagina del modelo en AI999X: https://www.ai999x.com/models/chemical-engineering-ai999x/
- Aplicacion de escritorio (Windows): https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-chemical-engineering-1.6.8-windows-x86_64.zip
- Aplicacion de escritorio (Linux): https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-chemical-engineering-1.6.8-linux-x86_64.tar.gz
- Linea de comandos (Windows): https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-windows-x86_64.zip
- Linea de comandos (Linux): https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-linux-x86_64.tar.gz
- Demo en navegador: https://www.ai999x.com/models/chemical-engineering-ai999x/#capabilities
- Video de demostracion (MP4): https://www.ai999x.com/?ax_shot=chemical-engineering-ai999x/clip.mp4
- Repositorio de escritorio y CLI (GitHub): https://github.com/AI999X/ai999x-desktop
