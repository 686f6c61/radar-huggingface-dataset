# BH-Language-AI/lumi-vl-8b-cua-4mp-orig

## Resumen

lumi-vl-8b-cua-4mp-orig es un adaptador LoRA experimental desarrollado por BH-Language-AI para tareas de computer-use y GUI grounding: localizar elementos de interfaz (botones, iconos, campos de texto) en capturas de pantalla y emitir coordenadas accionables. Se construye sobre el modelo base multimodal Qwen/Qwen3.5-9B (9,41 B de parametros, 32 capas, contexto de 262 000 tokens), y el repositorio contiene unicamente los pesos del adaptador (0,5 GB), no el modelo completo.

El modelo es relevante porque documenta una cadena completa de entrenamiento por etapas sobre el mismo backbone: de un 2,5 % inicial en ScreenSpot-Pro se pasa a un 39 % en la etapa 1, un 51,25 % en la etapa 2 con imagenes de 2 MP y un 64,5 % en la etapa 2 a 4 MP. Esta variante concreta corresponde a la etapa 5 (600 pasos adicionales, learning rate 3e-5) y su proposito es servir de evidencia de reproducibilidad: muestra que continuar el entrenamiento desde la etapa 2 degrada el comportamiento a 4 MP, bajando la metrica a un 60,0 %.

El autor marca explicitamente el checkpoint como experimental y no recomendado para produccion, remitiendo a la version fusionada (`lumi-vl-8b-cua-merged`) y a un sistema en cascada de tres modelos (`gama-cascade-sspro`) que reporta un 85,71 % en el conjunto completo de ScreenSpot-Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + texto) del modelo base Qwen3.5-9B, con adaptador LoRA (PEFT) |
| Parametros totales | 9,41 B en el modelo base; el adaptador LoRA se distribuye aparte (repo de 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bf16 en el modelo base (aprox. 18,8 GB); no se documentan cuantizaciones del adaptador |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (adaptador sobre base Qwen3.5-9B, tambien Apache-2.0) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer multimodal de 9,41 B de parametros con 32 capas, dimension oculta 4096 y ventana de contexto de 262 000 tokens. El modelo recibe imagenes de capturas de pantalla junto con instrucciones en lenguaje natural y produce, entre otras salidas, coordenadas de puntos sobre la imagen. La tarea objetivo es GUI grounding: el punto predicho debe caer dentro del bounding box del elemento, sin tolerancia.

El entrenamiento se organiza en etapas encadenadas documentadas en la model card: base (2,5 % en ScreenSpot-Pro), etapa 1 (39 %), etapa 2 a 2 MP (51,25 %) y etapa 2 a 4 MP (64,5 %). Esta variante concreta es la etapa 5, que continua desde la etapa 2 durante 600 pasos con learning rate 3e-5 sobre el conjunto original de 102 000 muestras a 4 MP. El resultado medido es de 60,0 % (240/400), lo que el autor interpreta como olvido del comportamiento aprendido a 4 MP. No se detallan en la informacion disponible la composicion exacta del dataset, el uso de RLHF o DPO, ni hiperparametros del adaptador (rango, alpha, modulos objetivo).

## Capacidades

- GUI grounding: localizacion de elementos de interfaz en capturas de pantalla mediante prediccion de coordenadas.
- Computer use (CUA): generacion de acciones sobre interfaces graficas a partir de instrucciones en lenguaje natural.
- Comprension multimodal: procesamiento conjunto de imagenes y texto heredado del modelo base Qwen3.5-9B.
- Razonamiento y generacion de texto: capacidades generales del modelo base, no evaluadas especificamente en este adaptador.
- Soporte multilingue: no documentado para el adaptador; la model card incluye ejemplos de prompt en croata.
- Tool calling y uso en agentes: no documentado en la informacion disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado para este adaptador.

## Casos de uso

- Automatizacion de pruebas de interfaz: dado un objetivo textual ("pulsa el boton de guardar"), el modelo devuelve coordenadas sobre la captura para que un agente ejecute el clic; su entrenamiento especifico en ScreenSpot-Pro lo hace adecuado para localizar controles en pantallas densas.
- Agentes de computer use en escritorio: integrado en un bucle de percepcion-accion, el adaptador permite a un agente identificar el siguiente elemento a interactuar en aplicaciones de escritorio, aprovechando la ventana de 262 000 tokens para mantener el historial de capturas y acciones.
- Reproduccion de resultados de investigacion: el checkpoint existe para reproducir la curva de entrenamiento de las etapas 1 a 5; es util en estudios sobre olvido catastrofico al continuar el ajuste fino de adaptadores multimodales.
- Generacion de datasets de grounding: el modelo puede etiquetar automaticamente capturas de pantalla con puntos candidatos para preentrenar o filtrar datos de entrenamiento de otros modelos de CUA.
- Evaluacion comparativa de adaptadores LoRA: al compartir base y receta con las variantes de etapa 2 y la version fusionada, sirve como referencia controlada en experimentos de hiperparametros (learning rate, pasos, resolucion de entrada).
- Prototipado de asistentes de soporte visual: en un entorno de desarrollo, el modelo puede responder preguntas sobre una captura ("donde esta la opcion de exportar") devolviendo la ubicacion del control, util para asistentes internos de formacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ScreenSpot-Pro (400 items @ 4 MP) | Precision de punto dentro de bbox | 60,0 % (240/400) | Medido para esta etapa 5 |
| ScreenSpot-Pro (400 items @ 4 MP), etapa 2 | Precision de punto dentro de bbox | 64,5 % (258/400) | Referencia de la etapa previa |
| ScreenSpot-Pro (400 items @ 4 MP), re-medicion independiente | Precision de punto dentro de bbox | 64,25 % (257/400) | Run independiente del 7.12.2026; diferencia de 1 item respecto a la cifra de la tarjeta |
| ScreenSpot-Pro completo (1.581 items, resolucion nativa) | Precision de punto dentro de bbox | 64,71 % (1.023/1.581) | Texto 76,05 % (743/977); icono 46,36 % (280/604) |
| ScreenSpot-Pro, sistema en cascada (gama-cascade-sspro) | Precision de punto dentro de bbox | 85,71 % (1.355/1.581) | Texto 92,9 %, icono 74,0 %; corresponde a otro sistema, no a este modelo |

Regla de evaluacion declarada: el punto predicho debe caer dentro del bounding box, sin tolerancia. Las predicciones por item estan publicadas en el repositorio `gama-cascade-sspro`.

## Requisitos de hardware

- VRAM estimada: el modelo base en bf16 ocupa aproximadamente 18,8 GB, por lo que la inferencia completa requiere al menos 24 GB de VRAM; con cuantizacion a 8 bits o 4 bits (no documentada para este adaptador) podria reducirse a rangos de 10-14 GB y 6-8 GB respectivamente, aunque estas cifras son estimaciones y no estan verificadas en la informacion disponible.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para inferencia en bf16; una RTX 4090 (24 GB) es el limite practico para bf16 con margen ajustado.
- GPU de consumo: cabe en RTX 4090 en bf16; en GPUs de 12-16 GB seria necesaria cuantizacion del modelo base, no documentada para este adaptador.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `transformers` y `peft` sobre Qwen3.5-9B; el ejemplo de la model card usa `AutoModelForCausalLM.from_pretrained` con `device_map="auto"`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; llama.cpp y Ollama requeririan fusionar el adaptador y convertir a GGUF, paso no descrito.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro | Licencia | Estado |
|---|---|---|---|---|---|
| lumi-vl-8b-cua-4mp-orig (este) | 9,41 B (base) + LoRA | 262 000 | 60,0 % (400 items @ 4 MP) | Apache-2.0 | Experimental, solo reproducibilidad |
| lumi-vl-8b-cua (etapa 2) | 9,41 B (base) + LoRA | 262 000 | 64,5 % (400 items @ 4 MP) | Apache-2.0 | Recomendado por el autor para produccion |
| lumi-vl-8b-cua-merged | 9,41 B (base fusionado) | 262 000 | No disponible | Apache-2.0 | Version fusionada que sustituye a este snapshot |
| gama-cascade-sspro | Cascada de tres modelos | No disponible | 85,71 % (1.581 items) | No disponible | Sistema completo, no un modelo unico |

No se dispone de datos de otros modelos de GUI grounding comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental y obsoleto: el autor indica explicitamente que no se recomienda para produccion y que ha sido sustituido por `lumi-vl-8b-cua-merged`.
- Degradacion por sobreentrenamiento: la etapa 5 reduce la precision a 4 MP de 64,5 % a 60,0 %, evidenciando olvido del comportamiento de la etapa 2.
- Brecha texto-icono: en la evaluacion completa a resolucion nativa, la precision en iconos (46,36 %) es muy inferior a la de texto (76,05 %), lo que limita su uso en interfaces dominadas por iconos.
- Sensibilidad a la resolucion: el rendimiento cambia entre 2 MP y 4 MP; el modelo no es robusto a cambios de escala de la captura.
- Sin datos de sesgo, alucinacion ni idiomas: la model card no documenta evaluaciones de sesgo, tasas de alucinacion ni cobertura linguistica del adaptador.
- Requiere el modelo base: al ser un adaptador LoRA, no es desplegable de forma autonoma; hay que cargar Qwen3.5-9B (aprox. 18,8 GB en bf16) y aplicar el adaptador.
- Riesgo de espejos desactualizados: el autor advierte de que copias en GitCode, CSDN y similares no se actualizan (por ejemplo, la correccion del tokenizer del 5.12.2026 puede faltar alli); la unica version oficial es la de Hugging Face.
- Licencia: Apache-2.0 en adaptador y base, sin restricciones adicionales conocidas para uso comercial, aunque el estado experimental desaconseja su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-4mp-orig
- Version fusionada: https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua-merged
- Modelo de etapa 2 (produccion segun el autor): https://huggingface.co/BH-Language-AI/lumi-vl-8b-cua
- Sistema en cascada: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Predicciones completas (1.581 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_native_1581.clean.jsonl
- Predicciones @ 4 MP (400 items): https://huggingface.co/BH-Language-AI/gama-cascade-sspro/blob/main/predictions/8b_4mp_400.jsonl
- Repositorio de evaluacion y scorer: https://github.com/gamai-io/cua
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
