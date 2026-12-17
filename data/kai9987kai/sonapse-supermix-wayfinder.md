# Kai9987kai/SONAPSE-SUPERMIX-WAYFINDER

## Resumen

SONAPSE-SUPERMIX-WAYFINDER es un proyecto de investigación publicado como release v1.0.0 que implementa un controlador recurrente minúsculo para un problema de navegación con observabilidad parcial: el agente lee una señal una sola vez y debe elegir la salida correcta en una bifurcación cuando la señal ya ha desaparecido. El paquete incluye entornos sintéticos emparejados (con respuestas opuestas e idénticas observaciones en la bifurcación), 95 ficheros de modelo, 75 máscaras de daño y código reproducible en Python y C99 con despliegue en navegador mediante WebAssembly.

El controlador es una red Elman con recorte de 16 unidades, entradas (señal, indicador de bifurcación, desplazamiento lateral relativo, indicador de ancho de carril y constante) y tres salidas (avanzar, izquierda, derecha). El formato de pesos propio WF1 ocupa 392 bytes (384 pesos int8 más dos escalas float32) y una máscara añade 48 bytes; la inferencia se realiza en float32. El autor recomienda como referencia un pestillo de un bit, y señala explícitamente que todos los checkpoints neuronales son experimentales.

Su relevancia es metodológica más que de producto: es un banco de pruebas pequeño y auditable para estudiar memoria recurrente, imitación, cuantización y robustez frente a daño en conexiones, con protocolo, hashes y paridad de ejecución documentados. No es un modelo de lenguaje ni un modelo generativo: no hay pesos en safetensors ni GGUF, y el repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente Elman con recorte (clipped Elman), 16 unidades |
| Parametros totales | 384 pesos int8 más dos escalas float32 (392 bytes en formato WF1); una máscara añade 48 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la memoria es el estado recurrente de 16 unidades) |
| Tipos de cuantizacion | Pesos int8 con dos escalas float32; inferencia en float32 |
| Idiomas soportados | No aplica (no es un modelo de texto); no disponible como lista de idiomas |
| Licencia | No disponible |
| Formato de pesos | WF1 propio (384 pesos int8 y dos escalas float32); cargadores en Python y adaptador C99 incluidos |

## Arquitectura y entrenamiento

El modelo es un controlador recurrente Elman de 16 unidades con recorte, implementado en `WAYFINDER/model.py`. Recibe cinco entradas (señal, indicador de bifurcación, desplazamiento lateral relativo, indicador de ancho de carril y una constante) y produce tres salidas (avanzar, izquierda, derecha). El estado recurrente actúa como memoria de la señal observada una sola vez, que es el mecanismo que se evalúa frente al pestillo de un bit de referencia.

El entrenamiento combina aprendizaje por refuerzo y por imitación, según las etiquetas del repositorio, e incluye cinco semillas de entrenamiento, controles reactivos, ramas de destilación, un seguimiento posterior y referencias afinadas. Se documentan 48 grupos de diseños retenidos y 44.736 filas registradas, con controles repetidos, sondas y un seguimiento tras observar una exposición desigual a empujones. El entrenamiento de máscaras se ejecutó fuera de línea. El proyecto incluye protocolo (`protocol.json`), resultados (`summary.json`), hashes y paridad de ejecución entre nativo y navegador.

## Capacidades

- Control de navegación en corredores sintéticos con observabilidad parcial: memorizar una señal y elegir la salida correcta tras desaparecer.
- Memoria recurrente de corto plazo mediante estado Elman de 16 unidades.
- Recuperación ante desvíos (detours) y adaptación a conexiones dañadas mediante máscaras de daño.
- Cuantización a int8 con escalas float32 y carga directa del formato WF1.
- Ejecución en navegador mediante WebAssembly sin dependencia de servidor, y ejecución nativa con adaptador C99 y cargador Python.
- Reproducibilidad: protocolo, hashes, registros por episodio y comprobación de paridad de ejecución.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en memoria recurrente con observabilidad parcial: usar los entornos emparejados de bifurcación para comparar un pestillo de un bit frente a controladores recurrentes con observaciones idénticas en el punto de decisión; es adecuado porque el banco de pruebas aísla la memoria como única variable.
- Estudio de imitación frente a refuerzo: las ramas de destilación y los controles reactivos permiten medir cuánto aporta cada paradigma en tareas de memoria de un solo bit.
- Análisis de robustez ante poda: aplicar las 75 máscaras (daño sin cambios, poda aleatoria y poda aprendida) al modelo uniforme en historia con la semilla correspondiente para estudiar el impacto en retención limpia y en recuperación tras daño.
- Validación de cuantización extrema: el formato WF1 de 392 bytes sirve para probar flujos de cuantización int8 con escalas float32 en un modelo lo bastante pequeño para inspeccionarlo por completo.
- Despliegue educativo en navegador: abrir `WAYFINDER/dist/index.html` y ejecutar "Run pair" para observar ambos controladores en directo con semilla de memoria 13, sin servidor.
- Verificación de reproducibilidad en CI: ejecutar `python world.py` (prueba de humo sin entrenamiento) y `python receipt.py` (verificación de inventario) como comprobaciones automáticas de integridad del paquete.
- Estudio de transferencia a hardware: el adaptador C99 y el formato de 392 bytes permiten portar el controlador a microcontroladores, aunque el autor indica que no se probaron robots físicos ni hardware embebido.

## Benchmarks y rendimiento

| Experimento | Finalización observada |
|---|---|
| Señal oculta limpia | Pestillo 100%, recurrente 90%, controles de reinicio y reactivos 50% |
| Desvíos con historial emparejado | Corrección dirigida 0%, corrección uniforme 8,75%, demostraciones 2,50% |
| Desvíos tras daño | Máscara aprendida 2,50%, máscara aleatoria 2,58%, daño sin cambios 3,00% |

Con empujones de entrenamiento igualados, la corrección dirigida alcanzó 6,04% frente a 8,96% de la uniforme. La máscara aprendida también redujo la retención limpia. Cuatro semillas de entrenamiento resolvieron todos los episodios de memoria limpia y una resolvió la mitad. Estos resultados conciernen únicamente a corredores sintéticos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 KB para los pesos (392 bytes en WF1, 440 bytes con máscara); el estado recurrente y las entradas son de 16 unidades en float32.
- GPU recomendadas: no se requiere GPU; el entrenamiento documentado es en CPU y la inferencia es trivial en CPU.
- Cabe en cualquier GPU de consumo y en microcontroladores en teoría, aunque el autor indica que no se probaron robots físicos ni hardware embebido.
- Opciones de despliegue: ejecución nativa con Python (`world.py`, `receipt.py`) y adaptador C99; ejecución en navegador vía WebAssembly abriendo `WAYFINDER/dist/index.html`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles como cifras publicadas; el autor solo documenta paridad de ejecución entre nativo y navegador (`parity.json`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SONAPSE-SUPERMIX-WAYFINDER | Controlador recurrente Elman para navegación parcialmente observable | 384 pesos int8 (392 bytes) | No aplica | Señal oculta limpia: 90% recurrente, 100% pestillo | No disponible | Hugging Face y GitHub |
| Pestillo de un bit (referencia incluida en el proyecto) | Máquina de estados de 1 bit | 1 bit de estado | No aplica | Señal oculta limpia: 100% | No disponible | Incluido en el ZIP |
| Controles reactivos (incluidos en el proyecto) | Política sin memoria | No disponible | No aplica | Señal oculta limpia: 50% | No disponible | Incluido en el ZIP |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los resultados conciernen únicamente a corredores sintéticos; no hay validación en entornos reales.
- El autor recomienda el pestillo de un bit como referencia y califica todos los checkpoints neuronales como experimentales.
- La corrección dirigida tras desvíos fue de 0% en el experimento principal y de 6,04% con empujones igualados, por debajo de la corrección uniforme (8,96%).
- La máscara aprendida redujo la retención limpia y no mejoró la recuperación tras daño (2,50% frente a 3,00% sin cambios).
- Una de las cinco semillas de entrenamiento solo resolvió la mitad de los episodios de memoria limpia, lo que indica alta varianza entre semillas.
- El entrenamiento de máscaras se realizó fuera de línea; no se probaron robots físicos ni hardware embebido.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingües, y no debe evaluarse con benchmarks de LLM.
- El repositorio de Hugging Face ocupa 0,0 GB y tiene 0 descargas y 0 likes; los artefactos se distribuyen principalmente en el ZIP v1.0.0 y en GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-WAYFINDER
- Descarga del proyecto completo (ZIP v1.0.0): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-WAYFINDER/resolve/v1.0.0/WAYFINDER.zip?download=true
- Código fuente en GitHub (commit cc47e433915e0979b47c909919c73f812abcbaa3): https://github.com/kai9987kai/SONAPSE-SUPERMIX-WAYFINDER/tree/cc47e433915e0979b47c909919c73f812abcbaa3
- Directorio de modelos (95 ficheros): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-WAYFINDER/tree/main/WAYFINDER/results/models
- Directorio de máscaras (75 máscaras): https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-WAYFINDER/tree/main/WAYFINDER/results/masks
