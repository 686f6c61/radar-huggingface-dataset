# BH-Language-AI/lumi-vl-8b-cua-base4mp

## Resumen

Lumi VL 8B CUA Base4MP es un adaptador LoRA experimental publicado por BH-Language-AI para el modelo base Qwen/Qwen3.5-9B, orientado a computer-use agents (CUA) y a la localizacion de elementos de interfaz grafica (GUI grounding). El modelo resuelve la tarea de identificar, a partir de una captura de pantalla, las coordenadas del elemento sobre el que debe actuar un agente automatico, un problema critico para la automatizacion de escritorio y navegador. Se trata de la etapa 7 de una cadena de entrenamiento incremental que parte del modelo base sin ajustar.

El adaptador se entrena directamente desde el modelo base durante 1800 pasos con capturas de 4 megapixeles y alcanza un 61,75 % (247/400) en el benchmark ScreenSpot-Pro, por debajo del 64,5 % de la etapa de produccion del mismo linaje (lumi-vl-8b-cua). El autor lo marca explicitamente como experimental y no recomendado para produccion. Su interes actual es de reproducibilidad: documenta la curva de aprendizaje de la linea CUA y sirve como referencia para entender como escala el ajuste fino con resoluciones altas.

El modelo base Qwen3.5-9B aporta 9,41 mil millones de parametros, 32 capas, una dimension oculta de 4096, contexto de 262 000 tokens y capacidad multimodal de vision y texto, con pesos en bf16 de aproximadamente 18,8 GB. El adaptador LoRA en si ocupa solo 0,5 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto) sobre Qwen3.5-9B con adaptador LoRA (PEFT) |
| Parametros totales | 9,41 mil millones (modelo base); el adaptador LoRA no se especifica en la informacion disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer multimodal de 32 capas y 4096 dimensiones ocultas con capacidad de procesar imagenes y texto y un contexto de 262 000 tokens. El entrenamiento de esta etapa parte del modelo base sin ajustar (no de una etapa anterior) y se ejecuta durante 1800 pasos con capturas de pantalla a 4 megapixeles. El repositorio incluye una nota sobre una correccion del tokenizer fechada el 2026-12-05, por lo que las copias espejo del repositorio pueden no reflejarla.

La model card reporta la curva de aprendizaje de la linea: base 2,5 %, etapa 1 39 %, etapa 2 a 2 MP 51,25 % y etapa 2 a 4 MP 64,5 %. Esta etapa 7 se situa en 58,3 % a los 600 pasos y 61,75 % a los 1800 pasos, con una tendencia estimada de unos +0,3 puntos por cada 100 pasos, lo que situaria la paridad con la etapa 2 de produccion en torno a los 3000 pasos o mas. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el uso de RLHF o DPO ni innovaciones de decodificacion.

## Capacidades

- GUI grounding: localizacion de elementos de interfaz en capturas de pantalla a alta resolucion (4 MP), devolviendo la posicion del elemento objetivo.
- Razonamiento multimodal sobre imagenes y texto, heredado del modelo base Qwen3.5-9B.
- Generacion de texto y comprension de instrucciones en lenguaje natural mediante plantilla de chat.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a computer-use agents, aunque la evaluacion publicada se limita a la tarea de grounding.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Automatizacion de escritorio: un agente captura la pantalla y consulta al modelo para obtener las coordenadas del boton o campo sobre el que debe hacer clic, lo que permite operar aplicaciones nativas sin API.
- Testing de interfaces graficas: el modelo localiza elementos por descripcion en capturas de alta resolucion y alimenta suites de pruebas visuales que verifican la presencia y posicion de controles.
- Asistencia en aplicaciones de ofimatica y CAD: los resultados por aplicacion de la model card (Excel 7/10, AutoCAD 14/29, DaVinci 20/35) indican un uso viable en flujos acotados de estas herramientas, siempre con supervision humana.
- Automatizacion de navegador web: localizacion de enlaces, campos y menus en paginas renderizadas a alta resolucion para agentes de scraping o rellenado de formularios.
- Investigacion en computer-use agents: el adaptador sirve como punto de partida reproducible para experimentar con ajuste fino de grounding a 4 MP y comparar curvas de aprendizaje.
- Generacion de datasets de anotacion: el modelo puede preetiquetar coordenadas de elementos en capturas masivas, que luego se revisan manualmente para entrenar modelos posteriores.
- Soporte a pipelines de accesibilidad: descripcion y localizacion de controles en pantalla para herramientas de asistencia que necesitan identificar elementos visuales.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre ScreenSpot-Pro (400 muestras a 4 MP):

| Modelo / etapa | Aciertos | Porcentaje |
|---|---|---|
| Modelo base sin ajustar | no disponible (2,5 % reportado en la cadena) | 2,5 % |
| Etapa 1 | no disponible | 39 % |
| Etapa 2 a 2 MP | no disponible | 51,25 % |
| Etapa 2 a 4 MP (produccion) | no disponible | 64,5 % |
| Etapa 7 a 600 pasos | no disponible | 58,3 % |
| Etapa 7 a 1800 pasos (este modelo) | 247/400 | 61,75 % |

Desglose por aplicacion de este modelo: DaVinci 20/35, EViews 38/40, Android 38/59, macOS 35/59, AutoCAD 14/29, Windows 35/66, Excel 7/10, Blender 33/60. La cifra de 85,71 % (1355/1581) corresponde a una cascada de tres modelos (GAMA-Cascade) y no a este adaptador.

## Requisitos de hardware

- VRAM estimada: el modelo base en bf16 requiere aproximadamente 18,8 GB, a los que se suma el adaptador LoRA (0,5 GB en repositorio). En cuantizacion de 8 bits se puede estimar en torno a 10-12 GB, aunque no se publican cifras oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) es suficiente para bf16 del modelo base y el adaptador.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion agresiva, en GPUs de 16 GB; no se confirma soporte en GPUs de 8 GB.
- Despliegue: transformers con PEFT para cargar el adaptador; vLLM, TGI o llama.cpp no estan confirmados en la informacion disponible para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (4 MP) | Licencia | Estado |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-base4mp (este) | 9,41 B + LoRA | 262k | 61,75 % (247/400) | Apache-2.0 | Experimental |
| lumi-vl-8b-cua (etapa 2) | 9,41 B + LoRA | 262k | 64,5 % (400 muestras) | Apache-2.0 | Produccion |
| GAMA-Cascade (27B + Indeed-UI-32B + KV-Ground-8B) | cascada de tres modelos | no disponible | 85,71 % (1355/1581) | no disponible | Publicado |
| Qwen3.5-9B (base) | 9,41 B | 262k | 2,5 % (cadena reportada) | Apache-2.0 | Base |

## Limitaciones y advertencias

- Marcado explicitamente como experimental y no recomendado para produccion por el propio autor; la version de produccion es lumi-vl-8b-cua (etapa 2).
- Rendimiento inferior a la etapa 2 de produccion (61,75 % frente a 64,5 %); se estiman mas de 3000 pasos para alcanzarla.
- Rendimiento desigual por aplicacion: Excel 7/10 y AutoCAD 14/29 frente a EViews 38/40, lo que limita su uso en dominios tecnicos.
- Riesgo de alucinacion de coordenadas en capturas con elementos ambiguos o de bajo contraste; requiere validacion en produccion.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento.
- Idiomas soportados no disponibles; el ejemplo de la model card esta en serbocroata.
- Las copias espejo del repositorio (GitCode, CSDN) pueden no incluir la correccion del tokenizer del 2026-12-05; usar exclusivamente el repositorio de Hugging Face.
- El benchmark de 85,71 % corresponde a la cascada GAMA-Cascade y no debe atribuirse a este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-base4mp
- Modelo de produccion (etapa 2): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Cascada GAMA-Cascade: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del benchmark cua: https://github.com/gamai-io/cua
- DOI del benchmark ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI de gama-mandate: https://doi.org/10.5281/zenodo.24732646
