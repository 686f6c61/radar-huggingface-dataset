# BH-Language-AI/bh-vision-2-8b-cura

## Resumen

BH-Vision-2-8B-CURA es un adaptador LoRA de tipo vision-language orientado a computer-use, desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B. Su funcion es convertir una captura de pantalla y una intencion textual en una llamada de herramienta estricta en JSON que un ejecutor puede correr directamente sobre la interfaz grafica: tap, click, type y scroll. El nombre CURA responde a "Computer-Use Reasoning + Actions" y el modelo se presenta como la generacion 2 de la familia BH-Vision, sustituyendo al modelo de grounding de etapa 2 lumi-vl-8b-cua.

El adaptador tiene un tamano aproximado de 465 MB (repositorio de 0,5 GB) y se distribuye bajo licencia Apache-2.0 tanto para la base como para el adaptador. Los idiomas declarados son bosnio, croata, serbio e ingles. La inferencia recomendada por el autor se hace con el modo de razonamiento desactivado, imagenes de hasta 4 MP y coordenadas normalizadas en el rango 0-1000, devolviendo JSON estricto como salida.

La relevancia del modelo esta en su enfoque acotado: no compite como modelo generalista, sino como pieza de un pipeline de agentes que operan GUIs. Su punto fuerte es el grounding heredado de la etapa 2 (66,10 % en ScreenSpot-Pro, frente a 67,28 % del baseline) y la accion de scroll, que el autor reporta al 100 % sobre 14 muestras. Sus debilidades son explicitas: las acciones de escritura de texto y el click con boton derecho estan infradotadas en el conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language sobre transformer Qwen3.5 (encoder visual Qwen3.5-VL + LLM Qwen3.5-9B) con adaptador LoRA r64 |
| Parametros totales | No disponible (modelo base Qwen3.5-9B; adaptador LoRA de ~465 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; el adaptador se carga en bfloat16 sobre la base) |
| Idiomas soportados | Bosnio (bs), croata (hr), serbio (sr), ingles (en) |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 montado sobre Qwen/Qwen3.5-9B, un modelo image-text-to-text. La arquitectura sigue un esquema clasico de dos torres: un encoder visual Qwen3.5-VL procesa capturas de pantalla de 2 a 4 MP y el LLM Qwen3.5-9B, con el adaptador LoRA, genera la accion en JSON. El adaptador se inicializa desde el adaptador de la etapa 2 (el modelo de grounding lumi-vl-8b-cua), de modo que hereda las capacidades de localizacion de elementos antes de aprender las acciones extendidas.

El entrenamiento se realizo en LUMI-G con 8 aceleradores MI250X el 24 de noviembre de 2026, con un learning rate de 2e-6 y 200 pasos, sobre 4.165 capturas de pantalla recolectadas. La distribucion de acciones del conjunto es muy desequilibrada: 3.639 muestras de tap, 623 de click, 355 de scroll y solo 76 de type. Esa asimetria explica directamente el comportamiento observado en evaluacion. La inferencia se configura con el modo de razonamiento desactivado, resolucion de 4 MP, salida JSON estricta y coordenadas en el rango 0-1000.

## Capacidades

- Grounding visual sobre capturas de pantalla: localiza elementos de la GUI y devuelve coordenadas normalizadas 0-1000.
- Accion tap: estable, heredada de la etapa 2, con salida `{"tool":"tap","args":{"x":..,"y":..}}`.
- Accion click: posicion correcta en la mayoria de los casos, aunque el campo `button` a menudo no se emite.
- Accion scroll: aprendida y fiable segun el autor (100 % sobre 14 muestras), con direccion como argumento.
- Accion type: soportada en el esquema JSON pero con rendimiento debil por falta de datos de entrenamiento.
- Salida en JSON estricto: el autor reporta 100 % de validez de JSON tanto en el baseline como en el adaptador.
- Soporte multilingue limitado a bosnio, croata, serbio e ingles.
- Integracion en bucles de agente: captura, accion, nueva captura, con el ejecutor externo aplicando la accion.
- No se declara soporte de tool calling generico fuera del esquema de acciones propio, ni capacidades de audio.

## Casos de uso

- Automatizacion de tareas de escritorio repetitivas: el modelo recibe una captura y una intencion ("abrir el menu de ajustes") y devuelve un tap con coordenadas, que un ejecutor aplica en un bucle de captura-accion.
- Pruebas de regresion de interfaz: integrado en un pipeline de CI que lanza la aplicacion, captura pantallas y verifica que los elementos esperados son localizables y accionables mediante taps y scrolls.
- Asistentes de accesibilidad: un usuario describe una accion en lenguaje natural y el modelo traduce la intencion a un tap o un scroll sobre la pantalla, con coordenadas normalizadas independientes de la resolucion.
- Navegacion de listas y contenido largo: la accion scroll, con direccion como argumento, permite a un agente recorrer feeds o resultados paginados sin intervencion humana.
- Extraccion guiada en flujos de formularios: combinado con la etapa 2 para el grounding de campos, el adaptador aporta la accion de click para enfocar el campo antes de que otro componente introduzca el texto.
- Agentes de soporte que operan paneles internos: el modelo localiza botones y menus en capturas de herramientas corporativas y emite la accion correspondiente, manteniendo el LLM fuera del sistema real y delegando la ejecucion en un executor aislado.
- Prototipado de agentes CUA en entornos controlados: util para experimentar con bucles de computer-use sobre Qwen3.5-9B sin entrenar desde cero, aceptando las limitaciones conocidas en type y click con boton.

## Benchmarks y rendimiento

Resultados medidos por el autor con el mismo procedimiento que en produccion (modo de razonamiento desactivado, 4 MP):

| Prueba | Baseline (etapa 2) | Actions-v1 (este modelo) | Delta |
|---|---|---|---|
| ScreenSpot-Pro (593 de 4.743, 26 apps) | 67,28 % | 66,10 % | -1,18 pp (menos de 1 error estandar) |
| Validez de JSON | 100 % | 100 % | Sin cambio |
| Scroll (evaluacion propia) | No disponible | 100 % (14/14) | Nueva capacidad |
| Tap con el prompt de acciones | No disponible | 16,7 % como tap (el resto click, semanticamente equivalente) | No disponible |
| Click (posicion) | No disponible | Posicion aproximada; `button` no se emite | Debil |
| Type | No disponible | 0 % | Debil |

ScreenSpot-Pro completo del modelo de etapa 2 publicado: 67,05 % (4.743 elementos, razonamiento activado). El autor indica que cada cifra publicada va acompanada de un comando, un fichero o la etiqueta "card-reported", y que las cifras no reproducidas figuran como retiradas en cua/CLAIMS.md.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa unos 465 MB y se carga sobre Qwen3.5-9B en bfloat16, por lo que el requisito dominante es el del modelo base completo, no el del adaptador.
- GPU recomendadas: el autor entreno en 8x MI250X (LUMI-G); para inferencia se puede usar cualquier GPU con memoria suficiente para el modelo base en bfloat16, como A100 o H100.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; el autor no publica variantes cuantizadas ni requisitos minimos.
- Opciones de despliegue: la model card solo documenta transformers con PEFT (`AutoModelForImageTextToText` + `PeftModel`) y `AutoProcessor`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-8B-CURA | Base Qwen3.5-9B + LoRA (~465 MB) | No disponible | Computer-use con acciones JSON | Apache-2.0 | Hugging Face |
| lumi-vl-8b-cua (etapa 2, mismo autor) | Base Qwen3.5-9B + LoRA | No disponible | Grounding GUI (solo tap) | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | Vision-language generalista | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Las acciones estan limitadas por los datos: type (76 muestras) y click con boton derecho (86 muestras) son demasiado escasos frente a 3.639 taps, por lo que el modelo tiende a elegir tap o click. El autor estima que se necesitan aproximadamente 10 veces mas datos para type y click derecho.
- La accion type obtiene 0 % en la evaluacion reportada; no es apta para produccion en su estado actual.
- La accion click localiza la posicion pero a menudo no emite el campo `button`.
- El grounding se mantiene al nivel de la etapa 2 (-1,2 pp, dentro del ruido); el autor recomienda usar el prompt de la etapa 2 para grounding y anadir acciones solo cuando sea necesario.
- El scroll se valido sobre solo 14 muestras, por lo que la cifra del 100 % tiene un intervalo de confianza amplio.
- Idiomas limitados a bosnio, croata, serbio e ingles; no se declara soporte de castellano.
- No se publican datos de sesgos, riesgo de alucinacion en la salida JSON ni comportamiento fuera de distribucion.
- El autor advierte que los mirrors en GitCode, AtomGit, CSDN y sitios similares no se actualizan; la unica version oficial es la de Hugging Face, y correcciones como la del tokenizer del 2026-12-05 pueden faltar en los mirrors.
- Licencia Apache-2.0 para base y adaptador, sin restricciones comerciales adicionales declaradas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-2-8b-cura
- Modelo de etapa 2: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de evaluacion cua: https://github.com/gamai-io/cua
- DOI del benchmark ScreenSpot-Pro del autor: https://doi.org/10.5281/zenodo.24732632
- DOI de gama-mandate 1.0.58: https://doi.org/10.5281/zenodo.24732646
