# BAAI/Tac-vla

## Resumen

Tac-VLA es un modelo de prediccion de acciones roboticas desarrollado por BAAI (Beijing Academy of Artificial Intelligence) que fusiona informacion visual, tactil y de lenguaje. El modelo esta disenado para tareas de manipulacion robotica donde la retroalimentacion tactil resulta critica, integrando nubes de puntos 3D de los dedos del robot junto con observaciones visuales y comandos en lenguaje natural para generar acciones motoras.

La innovacion principal es un mecanismo de fusion con compuertas (gated fusion) que codifica la nube de puntos tactil una sola vez por planificacion y modula su intensidad por canales segun las caracteristicas de la accion actual. Las observaciones tactiles invalidas o caducadas no alteran la prediccion original, lo que aporta robustez frente a sensores defectuosos o latencias.

La informacion publica disponible es muy limitada: la model card solo describe el uso basico de la API de fusion y no detalla arquitectura completa, tamano de parametros, datos de entrenamiento ni resultados de benchmarks. El modelo se distribuye como codigo Python (paquete `tac_vla`) con dependencias de PyTorch, no como pesos preentrenados en formato estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con fusion multimodal vision + tactil + lenguaje y mecanismo de gated fusion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (comandos en lenguaje natural; idiomas concretos no especificados) |
| Licencia | no disponible |
| Formato de pesos | no disponible (se distribuye como codigo Python; no se indican safetensors ni GGUF) |

## Arquitectura y entrenamiento

Tac-VLA es un modelo de tipo Vision-Language-Action orientado a robotica. La model card describe un componente de fusion (`TactileFusion`) que combina representaciones de acciones con caracteristicas tactiles codificadas a partir de nubes de puntos 3D de los dedos. El mecanismo funciona en dos fases: primero un codificador de nube de puntos procesa la observacion tactil una unica vez por ciclo de planificacion; despues, una compuerta (gate) modula por canales la intensidad de la senal tactil en funcion de las caracteristicas de la accion actual y de las caracteristicas tactiles.

El diseno incluye un parametro `max_age_ms` que descarta observaciones tactiles caducadas, y una bandera `valid` por observacion que impide que lecturas invalidas modifiquen la prediccion. La configuracion se carga mediante `TacVLAConfig.load()`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de acciones roboticas a partir de observaciones multimodales (vision, tactil, lenguaje).
- Fusion gated de senales tactiles 3D (nubes de puntos de los dedos) con representaciones de accion.
- Manejo robusto de sensores: descarte de observaciones tactiles caducadas (`max_age_ms`) e invalidas (`valid`).
- Codificacion eficiente de la nube de puntos tactil: una sola vez por planificacion.
- Interfaz programatica en Python con PyTorch (clases `TacVLAConfig`, `TactileFusion`, `Touch`).
- Soporte de comandos en lenguaje natural (idiomas concretos no especificados).
- No se documentan capacidades de tool calling, agentes multi-paso, modo thinking, vision general, audio ni matematicas.

## Casos de uso

- Manipulacion robotica de precision: el modelo integra la senal tactil de los dedos para ajustar acciones de agarre y contacto, donde la vision sola no basta para detectar fuerza o deslizamiento.
- Ensamblaje industrial con retroalimentacion tactil: en tareas de insercion de piezas, la fusion gated permite ponderar la senal tactil segun la fase de la accion, mejorando el control en contactos criticos.
- Robots colaborativos en entornos compartidos: la capacidad de descartar observaciones tactiles caducadas o invalidas aporta seguridad cuando un sensor falla o llega con retraso.
- Investigacion en VLA multimodal: el paquete `tac_vla` con su API de fusion sirve como base reproducible para experimentar con fusion vision-tactil-lenguaje en entornos simulados o reales.
- Prototipado rapido de politicas roboticas: el comando `python -m tac_vla.demo` y la suite de tests (`unittest`) permiten validar la instalacion y el comportamiento de la fusion antes de integrarla en un pipeline mayor.
- Integracion en pipelines de control robotico: al ser codigo Python con PyTorch, puede incrustarse en bucles de planificacion existentes que ya manejen observaciones visuales y comandos de lenguaje.
- Evaluacion de robustez sensorial: el parametro `max_age_ms` y la bandera `valid` permiten simular condiciones de sensor degradado y medir el impacto en la prediccion de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamano del modelo ni los pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye como paquete Python con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes (parametros, contexto, licencia, benchmarks) para establecer una comparativa cuantitativa con alternativas VLA como OpenVLA, RT-2 o Octo. La informacion publica de Tac-VLA se limita a la descripcion del mecanismo de fusion tactil y a la API de Python.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido.
- No se publican pesos preentrenados en formatos estandar (safetensors, GGUF); solo se describe el codigo y la API de fusion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- El modelo esta orientado exclusivamente a robotica con sensores tactiles; no es un LLM de proposito general.
- La ausencia de benchmarks impide evaluar su rendimiento frente a alternativas.
- El repositorio tiene muy poca traccion (2 descargas, 3 likes) y fue creado en diciembre de 2026, por lo que la madurez y el soporte comunitario son limitados.
- Requiere Python 3.11 o 3.12 y dependencias de PyTorch; no se documentan requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/BAAI/Tac-vla
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos).
