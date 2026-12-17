# MLOpsMENA/Masry-Speech-merged

## Resumen

Masry-Speech-merged es un modelo de texto a voz (TTS) especializado en arabe egipcio, desarrollado por MLOpsMENA como un merge de LoRA sobre el modelo base openbmb/VoxCPM2. El modelo parte de Masry-Speech (un ajuste fino de VoxCPM2 para arabe egipcio) y fusiona los adaptadores LoRA en los pesos base, dando como resultado un checkpoint unico listo para inferencia sin necesidad de cargar adaptadores por separado.

Con aproximadamente 2.290 millones de parametros y un repositorio de 5,0 GB en formato safetensors, el modelo se distribuye bajo licencia Apache 2.0 y soporta arabe y ingles. Su relevancia radica en cubrir una variante dialectal del arabe (egipcio) poco representada en los sistemas TTS comerciales, y en hacerlo con un modelo abierto y con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face.

La libreria asociada es `voxcpm`, y el modelo declara compatibilidad con vLLM y vLLM-omni, lo que facilita su despliegue en infraestructura de inferencia de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (modelo de texto a voz basado en transformer; detalles internos no disponibles) |
| Parametros totales | 2.290.004.544 (~2,29 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (egipcio) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre openbmb/VoxCPM2, un sistema de texto a voz de la familia VoxCPM. La variante Masry-Speech fue ajustada para arabe egipcio mediante LoRA, y esta version "merged" integra los pesos del adaptador directamente en el modelo base. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es el propio proceso de merge de LoRA: permite distribuir un unico checkpoint autocontenido en safetensors, eliminando la necesidad de gestionar adaptadores en produccion y simplificando el despliegue con librerias como vLLM y vLLM-omni. El pipeline declarado en el Hub es `text-to-speech`.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe egipcio e ingles.
- Generacion de audio a partir de texto mediante la libreria `voxcpm`.
- Compatibilidad declarada con vLLM y vLLM-omni para inferencia optimizada.
- Modelo autocontenido tras el merge de LoRA, sin necesidad de cargar adaptadores.
- No se dispone de informacion sobre clonacion de voz, control de prosodia, tool calling ni capacidades de agentes.

## Casos de uso

- Atencion al cliente en arabe egipcio: el modelo puede generar respuestas habladas naturales para usuarios de Egipto, un dialecto con escasa cobertura en TTS comerciales, integrandose en IVR o asistentes telefonicos.
- Audiolibros y contenido educativo en arabe dialectal: permite convertir textos en narracion con pronunciacion egipcia, adecuada para material divulgativo dirigido a audiencias locales.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de noticias, articulos o documentos en arabe egipcio e ingles dentro de aplicaciones de lectura asistida.
- Doblaje y locucion automatizada: generacion de voces para videos, anuncios o materiales formativos en arabe egipcio, reduciendo costes frente a locucion humana.
- Asistentes de voz embebidos: integracion en dispositivos o aplicaciones moviles que requieran respuestas habladas en dialecto egipcio, aprovechando el despliegue via vLLM-omni.
- Prototipado de interfaces conversacionales: evaluacion rapida de experiencias de voz en arabe egipcio antes de invertir en modelos propietarios o voces personalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~2,29 mil millones de parametros, en precision FP16 el peso ronda los 4,6 GB, por lo que se estima un consumo de VRAM en torno a 6-8 GB incluyendo overhead, aunque no hay datos confirmados.
- GPU recomendadas: no disponibles de forma oficial; por tamano, cabria en GPU consumer como RTX 3090 o RTX 4090, y en GPU de datacenter como A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU consumer: previsiblemente si (RTX 3090/4090), aunque no confirmado por el autor.
- Opciones de despliegue: vLLM y vLLM-omni (declarados en los tags); la libreria `voxcpm` es la indicada en el Hub. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masry-Speech-merged | ~2,29 mil millones | No disponible | Arabe (egipcio), ingles | Apache 2.0 | Gated en Hugging Face |
| openbmb/VoxCPM2 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| MLOpsMENA/Masry-Speech (base del merge) | No disponible | No disponible | Arabe (egipcio), ingles | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar especializado en arabe egipcio, es previsible un rendimiento inferior en otras variantes del arabe o en ingles.
- Riesgo de alucinacion: no aplica de forma directa en TTS, pero pueden producirse errores de pronunciacion o prosodia en textos fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: solo se declaran arabe e ingles; no hay datos sobre longitud maxima de texto de entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al modelo es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: el modelo tiene muy pocas descargas (4) y 0 likes, lo que sugiere escasa validacion comunitaria; no hay benchmarks publicados ni documentacion tecnica detallada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MLOpsMENA/Masry-Speech-merged
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Modelo previo del merge: https://huggingface.co/MLOpsMENA/Masry-Speech
