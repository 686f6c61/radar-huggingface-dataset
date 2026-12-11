# HomeTrace/HomeTrace

## Resumen

HomeTrace es un sistema de reconocimiento de actividad humana (HAR, por sus siglas en ingles) en entornos de hogar inteligente, desarrollado por el equipo del mismo nombre. A diferencia de un modelo de lenguaje, se trata de un pipeline de aprendizaje profundo que combina metadatos de comunicacion Wi-Fi y Zigbee cifrados, con mediciones opcionales de potencia de enchufes inteligentes, para inferir que actividad esta realizando una persona en casa sin necesidad de camaras ni wearables.

El sistema aborda un problema concreto: las alternativas tradicionales de sensing continuo plantean problemas de privacidad (camaras) o de adherencia (wearables), y el acceso a APIs de dispositivos IoT depende de cada fabricante. HomeTrace propone usar unicamente caracteristicas observables del trafico de red y de la potencia electrica, sin descifrar payloads ni depender de APIs propietarias.

Tecnicamente, HomeTrace no es un transformer de lenguaje: combina unidades recurrentes con compuertas (GRU) para codificar la memoria temporal de cada dispositivo y un grafo espacio-temporal con atencion temporal y paso de mensajes entre dispositivos de la misma habitacion o adyacentes. El repositorio (2,0 GB) incluye codigo e informacion del dataset, que comprende 730 sesiones de cinco participantes, 15 actividades y 34 dispositivos a lo largo de 67 dias. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: GRU por dispositivo + grafo espacio-temporal con atencion temporal y message passing |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de inferencia de aproximadamente 30 ms por ventana) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio con codigo e informacion del dataset) |

## Arquitectura y entrenamiento

HomeTrace se estructura en tres componentes. Primero, la extraccion de eventos a nivel de dispositivo convierte rafagas de trafico Wi-Fi, tramas Zigbee y cambios de potencia de enchufes inteligentes en eventos observables. Segundo, una codificacion temporal por dispositivo mantiene memorias especificas mediante GRU, capturando la evidencia de actividad a lo largo del tiempo. Tercero, un modulo de aprendizaje en grafo espacio-temporal combina atencion temporal sobre las representaciones actuales e historicas con paso de mensajes espaciales entre dispositivos de la misma habitacion o de habitaciones adyacentes; las representaciones resultantes se agregan mediante pooling a nivel de grafo y se pasan a un clasificador de actividad.

El diseno esta pensado para tolerar evidencia incompleta: al fusionar informacion actual e historica de los dispositivos restantes, el sistema puede reconocer actividades aunque falten observaciones de dispositivos clave. El entrenamiento se realiza sobre un dataset propio recogido durante 67 dias con cinco participantes, 15 clases de actividad y 34 dispositivos comerciales (27 Wi-Fi y 7 Zigbee). No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Reconocimiento de 15 clases de actividad humana en el hogar a partir de metadatos de comunicacion Wi-Fi y Zigbee.
- Uso opcional de mediciones de potencia de enchufes inteligentes para mejorar la precision.
- Funcionamiento sin descifrar payloads de aplicacion ni depender de APIs de estado de dispositivos.
- Tolerancia a observaciones faltantes: reconoce actividades aunque se eliminen las observaciones de los dispositivos clave de cada actividad.
- Modelado espacio-temporal: combina evidencia temporal (GRU y atencion temporal) con relaciones espaciales entre habitaciones.
- Inferencia en tiempo real en hardware de borde (Jetson Orin Nano) con aproximadamente 30 ms por ventana.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Monitorizacion de personas mayores que viven solas: el sistema detecta actividades diarias (cocinar, ducharse, salir) a partir del trafico de red y la potencia, sin camaras, y puede alertar de anomalias o inactividad prolongada.
- Asistencia domestica automatizada: con 15 clases de actividad reconocidas y latencia de 30 ms por ventana, permite disparar automatizaciones del hogar (iluminacion, climatizacion) en funcion de lo que la persona esta haciendo.
- Investigacion en HAR sin invasion de privacidad: el dataset de 730 sesiones y 67 dias sirve como referencia reproducible para comparar tecnicas de reconocimiento de actividad basadas en metadatos de red.
- Despliegue en dispositivos de borde: la inferencia en Jetson Orin Nano con MCC de 0,730 en tiempo real lo hace apto para pasarelas domesticas con recursos limitados.
- Deteccion de rutinas y patrones de comportamiento a largo plazo: las memorias temporales por dispositivo permiten analizar cambios de rutina durante semanas, util en estudios de salud conductual.
- Sistemas de seguridad pasiva del hogar: la combinacion de evidencia de multiples dispositivos y habitaciones permite inferir presencia y tipo de actividad sin sensores dedicados adicionales.
- Evaluacion de robustez ante fallos de sensores: la capacidad de mantener precision (MCC 0,804) al eliminar dispositivos clave lo hace util en entornos donde algunos dispositivos dejan de reportar.

## Benchmarks y rendimiento

| Metrica | Configuracion | Resultado |
|---|---|---|
| MCC (evaluacion offline por ventanas) | Wi-Fi + Zigbee | 0,762 |
| MCC (evaluacion offline por ventanas) | Wi-Fi + Zigbee + potencia de enchufes | 0,832 |
| MCC (test con observaciones de dispositivos clave eliminadas) | Wi-Fi + Zigbee + potencia | 0,804 |
| MCC (despliegue en tiempo real, Jetson Orin Nano) | Wi-Fi + Zigbee + potencia | 0,730 |
| Tiempo de computo por ventana | Jetson Orin Nano | aproximadamente 30 ms |

No se han publicado resultados de benchmarks comparativos con otros sistemas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es ligero y se ha desplegado en un Jetson Orin Nano, un modulo de borde con memoria unificada.
- GPU recomendadas: no se especifican; el despliegue validado es en Jetson Orin Nano (GPU integrada Ampere).
- Cabe en GPU de consumo: previsiblemente si, dado el despliegue en hardware de borde, aunque no se detallan requisitos minimos en la informacion disponible.
- Opciones de despliegue: ejecucion del codigo del repositorio en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: aproximadamente 30 ms por ventana en Jetson Orin Nano; no se proporcionan cifras de throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros sistemas de HAR basados en metadatos de red, y las alternativas habituales del dominio (sensores de puerta, camaras, wearables) no son directamente comparables en parametros ni contexto.

## Limitaciones y advertencias

- El dataset es limitado: cinco participantes, 67 dias y un unico entorno domestico; la generalizacion a otros hogares, dispositivos y paises no esta validada.
- El rendimiento depende de la disponibilidad y densidad de dispositivos Wi-Fi y Zigbee; en hogares con pocos dispositivos la evidencia puede ser insuficiente.
- El reconocimiento se limita a las 15 clases de actividad del dataset; actividades no contempladas no se detectaran correctamente.
- Riesgo de confusion entre actividades con patrones de comunicacion similares, mitigado parcialmente por el modelado temporal y espacial.
- No se detallan sesgos demograficos ni de comportamiento; los cinco participantes pueden no representar la diversidad de rutinas reales.
- La licencia MIT permite uso comercial, pero el sistema se distribuye como codigo de investigacion; no se especifican garantias de soporte ni mantenimiento.
- Posibles requisitos legales y de consentimiento en el despliegue real de monitorizacion de personas, aunque no se acceda a payloads cifrados.
- No es un modelo de lenguaje: no puede usarse para generacion de texto, codigo ni tareas conversacionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HomeTrace/HomeTrace
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
