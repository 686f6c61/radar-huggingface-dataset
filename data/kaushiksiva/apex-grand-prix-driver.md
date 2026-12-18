# kaushiksiva/apex-grand-prix-driver

## Resumen

Apex pace-recovery driver es un agente de conduccion autonoma para simulacion de carreras, publicado por el usuario kaushiksiva en Hugging Face bajo el identificador `kaushiksiva/apex-grand-prix-driver`. No es un modelo de lenguaje: se trata de un controlador que combina una red neuronal ResNet-18 truncada hasta la capa 2 (hasta layer2) con logica de planificacion de trayectoria y gestion de carrera. La inferencia es completamente offline y solo requiere NumPy, lo que elimina dependencias de Torch en tiempo de ejecucion.

La revision publicada (GP2 clear-road planning con GP6 traffic steering) recupera ajustes de velocidad en pista libre (maximo 8 m/s, allowance lateral de 10 m/s², frenada de 9.5 m/s², lookahead 0.9 + 0.22 × velocidad con tope de 2.6 m) manteniendo enrutado de tres ticks claros, memoria de servicio en boxes y prevision de neumaticos para la vuelta siguiente. El modelo se entrena con imitation learning sobre datos de Godot de los circuitos de Spielberg y Silverstone, usando Spa como validacion y Zandvoort para desarrollo del controlador. La relevancia actual radica en que demuestra un pipeline de conduccion autonoma ligero, sin GPU y con latencias de milisegundos, reproducible en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 truncada hasta layer2 (red neuronal convolucional) combinada con controlador de planificacion y reglas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | arrays NumPy empaquetados en el repositorio (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

El componente neuronal es una ResNet-18 truncada hasta la capa 2, cuyos arrays son identicos a los de la revision `69cc6e77a5c852b38a2b8b8cad24db6b769c5993`. Sobre esa representacion visual se construye un controlador con logica explicita de planificacion: ajustes de velocidad en pista libre, allowance lateral, frenada, margen de reaccion, lookahead dependiente de la velocidad, enrutado de tres ticks claros, memoria de servicio en boxes y prevision de neumaticos para la siguiente vuelta. El camino aprendido de trafico y fallback mantiene un limite de curva separado de 5.5 m/s².

El entrenamiento utiliza imitation learning con datos de Godot de Spielberg y Silverstone, con Spa como circuito de validacion y Zandvoort excluido del entrenamiento pero usado para desarrollo del controlador. No se incluye dataset en el repositorio. La inferencia es offline y solo NumPy, y la comprobacion publica de ABI ejecuto 320 acciones con llamadas de red de Python denegadas y sin importar Torch. Pasaron 121 tests unitarios. No se especifica el numero de tokens, episodios ni composicion del dataset.

## Capacidades

- Conduccion autonoma en simulacion de carreras sobre circuitos de Godot (Spielberg, Silverstone, Spa, Zandvoort).
- Planificacion de velocidad en pista libre con parametros acotados (8 m/s maximo, lookahead hasta 2.6 m).
- Gestion de trafico mediante camino aprendido y fallback con limite de curva de 5.5 m/s².
- Enrutado de tres ticks claros para decisiones de trayectoria.
- Memoria de servicio en boxes y prevision de neumaticos para la vuelta siguiente.
- Reduccion de velocidad ante grip observado y strikes de limite de pista.
- Inferencia offline con NumPy, sin Torch ni red.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Investigacion en imitation learning para conduccion: el modelo sirve como referencia reproducible de un pipeline ResNet-18 truncada + controlador de reglas, con codigo y revision fijados en el repositorio de GitHub.
- Evaluacion de controladores en CPU: al requerir solo NumPy, permite ejecutar inferencia en entornos sin GPU y medir latencias reales (p95 de 5.43 ms en solo y 10.64 ms con trafico sintetico en la sonda Linux).
- Desarrollo de planificadores de velocidad: los parametros acotados (allowance lateral, frenada, lookahead) permiten experimentar con ajustes de conduccion sin reentrenar la red.
- Simulacion de gestion de carrera: la memoria de servicio en boxes y la prevision de neumaticos permiten probar estrategias de parada y compuestos en circuitos publicos.
- Validacion de robustez ante fallos: el modelo se ha probado con arranques de grip reducido cerca del borde, fallos sinteticos de direccion, camara CPU 320×240 y radar sintetico fuera de curva, lo que lo hace util como banco de pruebas de casos limite.
- Benchmarking de latencia en subprocesos: la sonda de CPU fisica Linux con fotogramas grabados de Godot permite comparar tiempos de ida y vuelta en distintos entornos de despliegue.

## Benchmarks y rendimiento

| Circuito | Tiempo medio (esta revision) | Tiempo medio (GP6 anterior) | Excursiones |
|---|---|---|---|
| Spielberg | 46.43 s | 65.35 s | 0 |
| Silverstone | 64.61 s | 90.11 s | 0 |
| Spa | 76.32 s | 109.38 s | 0 |
| Zandvoort | 48.67 s | 67.50 s | 0 |

Medias sobre tres semillas emparejadas de camara publica por circuito. La vuelta exacta empaquetada de Silverstone semilla 0 completo en 64.61 s, valida con cero excursiones; el comando GP2 original reprodujo 64.71 s. El candidato seleccionado paso 76 comprobaciones locales posteriores (12 vueltas solo con semillas nuevas, 40 vueltas en cuatro stints de diez, ocho arranques de grip reducido cerca del borde, ocho vueltas con fallo sintetico de direccion, cuatro vueltas con camara CPU 320×240 y cuatro casos de radar sintetico fuera de curva), todas sin excursiones de limite de pista.

Latencia: una sonda de subproceso Linux en CPU fisica con fotogramas grabados de Godot midio 75 acciones solo con p95 de 5.43 ms y 75 acciones con trafico sintetico con p95 de 10.64 ms, sin respuestas por encima de 50 ms. Una muestra extendida de 1000 acciones registro 0 respuestas iguales o superiores a 50 ms. El stint original de Spa registro una llamada de control de 125.068 ms, por lo que la puerta de cero llamadas tardias fallo; la causa no esta confirmada.

## Requisitos de hardware

- VRAM estimada: no disponible; la inferencia es NumPy en CPU y el tamano del repo es 0.0 GB.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer; se ha probado en CPU fisica Linux con subprocesos.
- Opciones de despliegue: ejecucion directa con NumPy mediante el punto de entrada `driver:Drive` del repositorio de codigo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: p95 de 5.43 ms en solo y 10.64 ms con trafico sintetico; 1000 acciones sin respuestas de 50 ms o mas; un outlier de 125.068 ms en el stint original de Spa.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. El modelo es un controlador de conduccion autonoma especifico para simulacion de carreras, no un modelo de lenguaje, y la ficha no proporciona alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apex pace-recovery driver | no disponible | no aplica | 46.43 s Spielberg, 64.61 s Silverstone, 76.32 s Spa, 48.67 s Zandvoort | no disponible | Hugging Face y GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento solo cubre Spielberg y Silverstone, con Spa en validacion y Zandvoort en desarrollo; no hay afirmacion de generalizacion a circuitos no vistos y el circuito oculto GP5 no esta disponible localmente.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la planificacion depende de reglas y de la red truncada; el radar es sintetico y no hay cuerpos fisicos de colision con oponentes.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial.
- Caveats para produccion: el servicio en boxes es virtual sobre la carretera principal y las comprobaciones no validan trafico oficial de carrera ni navegacion por el pit-lane. La sonda de latencia no corresponde al worker oficial ni garantiza cuotas de CPU o IPC. El outlier de 125.068 ms en Spa impidio pasar la puerta de cero llamadas tardias. Se requiere practica oficial; publicar esta revision no la envia ni modifica ninguna ronda bloqueada. No se incluye dataset.

## Enlaces

- Hugging Face: https://huggingface.co/kaushiksiva/apex-grand-prix-driver
- Codigo: https://github.com/KaushikSiva/apex-lab
- Revision de codigo: `18bb02870723e5ea0a2d989b49bce60f9cb3c1b9`
- Revision de arrays neuronales: `69cc6e77a5c852b38a2b8b8cad24db6b769c5993`
- Mediciones y limites: `validation.json` (referenciado en la model card, no enlazado directamente)
