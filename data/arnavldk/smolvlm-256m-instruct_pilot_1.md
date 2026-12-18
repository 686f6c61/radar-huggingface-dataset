# Arnavldk/SmolVLM-256M-Instruct_Pilot_1

## Resumen

SmolVLM-256M-Instruct_Pilot_1 es un ajuste fino completo del modelo vision-lenguaje SmolVLM-256M-Instruct de Hugging Face, desarrollado por el usuario Arnavldk. Su proposito no es la generacion de texto general, sino actuar como politica de control para aterrizar un Cessna 172 SP simulado en X-Plane 12: recibe una imagen de cabina, lecturas publicas de instrumentos y el historial reciente de controles, y propone una llamada a herramienta del Model Context Protocol (MCP) en cada paso.

El modelo conserva el backbone Idefics3 del SmolVLM original (256,8 millones de parametros) y anade capas especificas de simulador: un codificador numerico de historial y cabezales de control personalizados. Se entreno mediante imitation learning y DAgger sobre datos de vuelo simulados. Su relevancia es acotada pero interesante como ejemplo de aplicacion de un VLM pequeno a un dominio de control secuencial con tool calling, no como modelo de proposito general.

El autor lo restringe explicitamente a investigacion en simulacion: solo se ha probado en aproximaciones finales centradas de dos millas nauticas y con tiempo calmado, sin capacidad demostrada para aviones reales, despegues, posiciones de inicio arbitrarias ni aproximaciones con turbulencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Idefics3 (vision-lenguaje transformer) con codificador numerico de historial y cabezales de control anadidos |
| Parametros totales | 256.779.644 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial de hasta 20 pasos previos en la interfaz de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT para las contribuciones originales; el modelo base es Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es Idefics3, la arquitectura del SmolVLM-256M-Instruct original, cuya configuracion se preserva en `config.json`. Sobre esa base el autor anadio un codificador numerico de historial y cabezales de control propios que un pipeline estandar de generacion de texto omitiria. La entrada visual se prepara como imagen RGB de 128 x 128 y el historial se codifica como tensor de 21 x 48 caracteristicas. La salida no es texto libre, sino una llamada a herramienta MCP con los campos `tool` y `arguments`.

El entrenamiento se realizo mediante imitation learning y DAgger (Dataset Aggregation), tecnicas de aprendizaje por imitacion iterativo en las que un experto etiqueta los estados visitados por la politica. El checkpoint corresponde a la epoca 3 del entrenamiento, segun el smoke test incluido. No se dispone de datos sobre el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decision de control secuencial: propone una llamada `set_flight_controls` por paso a partir de la observacion actual y el historial.
- Comprension de imagen de cabina: procesa imagenes RGB de 128 x 128 del simulador.
- Integracion con instrumentos: consume los objetos `instruments` y `navigation` del perfil `stock_c172_sp_shared_flight_data_v1` de X-Plane.
- Tool calling via Model Context Protocol (MCP): la salida es una propuesta de llamada con nombre de herramienta y argumentos.
- Memoria de corto plazo: utiliza hasta 20 pares previos de observacion y accion aplicada como contexto.
- No dispone de generacion de texto libre, razonamiento general, codigo, matematicas ni capacidades multilingues documentadas.
- No se documentan capacidades de vision mas alla de la imagen de cabina ni modos especiales como thinking.

## Casos de uso

- Investigacion en aprendizaje por imitacion aplicado a control: el modelo sirve como politica de referencia para estudiar tecnicas de DAgger en un dominio de simulacion acotado, con observaciones multimodales y acciones discretas.
- Evaluacion de tool calling en agentes pequenos: permite analizar como un VLM de 256 millones de parametros puede emitir llamadas MCP coherentes en un bucle de control, sirviendo de linea base para modelos mayores.
- Aterrizaje automatizado en X-Plane 12: en aproximaciones finales centradas de dos millas nauticas y con tiempo calmado, el modelo propone los controles de vuelo, siempre con un cliente separado que valida y aplica las comandos.
- Banco de pruebas de agentes de simulacion: puede integrarse en pipelines de investigacion que generan vuelos sinteticos para estudiar estabilidad de politicas entrenadas con imitation learning.
- Docencia sobre vision-lenguaje y control: ejemplo didactico de como anadir cabezales de control y un codificador de historial a un VLM preentrenado sin reentrenar el backbone desde cero.
- Prototipado de interfaces MCP: sirve para validar el diseno de esquemas de herramientas y observaciones en un entorno simulado antes de escalar a modelos mas capaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa aproximadamente 1,0 GB en safetensors, por lo que cabe holgadamente en cualquier GPU con 2 GB o mas; el autor ejecuta el smoke test en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente, y tambien funciona en CPU.
- Cabe en GPU consumer: si, incluida la mayoria de tarjetas de gama baja y media.
- Opciones de despliegue: el autor proporciona un cargador propio (`pilot.py`) con `load_pilot()` y `warm()`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el autor advierte de que un pipeline estandar de generacion de texto omitiria los cabezales personalizados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM-256M-Instruct_Pilot_1 | 256,8 M | no disponible | sin benchmarks publicados | MIT (contribuciones) / Apache 2.0 (base) | Hugging Face, 30 descargas |
| HuggingFaceTB/SmolVLM-256M-Instruct | 256 M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, modelo base |
| SmolVLM-500M-Instruct | 500 M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| SmolVLM2-256M-Video-Instruct | 256 M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa es limitada: el modelo solo es comparable al SmolVLM original en backbone, pero su tarea (control de simulador via MCP) no tiene equivalentes directos documentados en la informacion disponible.

## Limitaciones y advertencias

- Restriccion de uso: el autor lo declara explicitamente para investigacion en simulacion; no hay capacidad demostrada para aviones reales.
- Alcance reducido: solo probado en aproximaciones finales centradas de dos millas nauticas y en tiempo calmado; no se ha demostrado en despegues, posiciones de inicio arbitrarias ni turbulencia.
- Dependencia de un cliente externo: el cargador no se conecta a X-Plane; se necesita un cliente de simulador separado para obtener observaciones, validar llamadas y aplicar comandos.
- Integracion no estandar: requiere `pilot.py` y las dependencias de `requirements.txt`; un pipeline de generacion de texto convencional no carga los cabezales de control.
- Verificacion de integridad: el cargador comprueba hashes de modelo y configuracion contra `identity.json`, lo que anade friccion si se modifica el checkpoint.
- Sin datos de sesgos, alucinacion ni rendimiento multilingue: no disponibles en la model card.
- Licencia: la designacion MIT cubre solo las contribuciones originales; el backbone deriva de SmolVLM-256M-Instruct bajo Apache 2.0, por lo que conviene revisar ambas condiciones para uso comercial.
- Repositorio con muy poca traccion (30 descargas, 0 likes) y sin pipeline declarado en el Hub, lo que limita la evidencia externa de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Arnavldk/SmolVLM-256M-Instruct_Pilot_1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct/tree/d039ab0d4b9311b617e8ffec1d06c8464364aeb3
- Licencia Apache 2.0 del modelo base: ./LICENSE-APACHE-2.0.txt (en el repositorio del modelo)
