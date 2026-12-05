# AletheiaAING/gemma-0.4B-translate-rl

## Resumen

gemma-0.4B-translate-rl es un repositorio de archivo publicado por AletheiaAING que contiene los checkpoints intermedios y alternativos de su traductor automatico de ingles a lenguas africanas, construido sobre google/gemma-3-270m-it. El modelo final vive en repositorios separados (BeardedMonster/gemma-3-385m-translate-best y su variante cientifica), y este repositorio conserva el historial completo de entrenamiento para permitir la reproducibilidad de los experimentos. La rama main apunta al modelo general final, mientras que el resto de ramas (sft, latest, stage-a, stage-b1, science-*, long-rl, experiments-*, growth-*) documentan fases de SFT, RL con GRPO y ablaciones.

El modelo parte de la arquitectura Gemma 3 text (transformer decoder-only) con 385.144.448 parametros reales segun safetensors, tras un crecimiento desde los 270M del modelo base. Su especialidad es la traduccion unidireccional de ingles a 124 lenguas africanas, cubriendo 125 etiquetas de idioma (incluido el propio ingles). Cada checkpoint es una rama independiente del repositorio y se carga igual que el modelo final.

La relevancia actual reside en su enfoque para lenguas de bajos recursos: incorpora etiquetas de idioma de un solo token en formato de identificador ISO, entrenamiento supervisado sobre datos paralelos y un refinamiento con RL (GRPO) usando una recompensa de estimacion de calidad sin referencia. El modelo final general alcanza chrF++ 31,66 en FLORES+ devtest (54 lenguas, decodificacion greedy) y 0,628 en AfriCOMET retenido, cifras que sirven de referencia para evaluar los checkpoints archivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 385.144.448 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de carga) |
| Idiomas soportados | 125 etiquetas: en y 124 lenguas africanas (yor, hau, ibo, pcm, swh, amh, zul, afr, som, wol, bam, ful, etc.) |
| Licencia | other (uso comercial libre con atribucion obligatoria a Aletheia AI y sujeta a los Terminos de uso de Gemma 3) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-3-270m-it, un transformer decoder-only de la familia Gemma 3 en su variante solo texto. El autor lo hizo crecer hasta 385M parametros e incorporo 125 etiquetas de idioma de un solo token con formato `<iso>`, lo que permite condicionar la generacion por lengua de destino sin coste adicional apreciable en la longitud del prompt. La traduccion es estrictamente unidireccional: de ingles a lenguas africanas.

El entrenamiento consta de tres etapas. Primero, un ajuste supervisado (SFT) sobre datos paralelos y de instrucciones ingles-lenguas africanas. Despues, un refinamiento con RL mediante GRPO que emplea una recompensa de estimacion de calidad sin referencia (reference-free), ejecutado en varias fases (stage-a, stage-b1). Finalmente, la variante cientifica anade un paso de ajuste sobre el corpus AfriScience-MT. El repositorio documenta ademas ablaciones (experiments-e04-*), ejecuciones con semillas distintas, un experimento de RL sobre documentos largos (long-rl, considerado poco fiable) y modelos base mas pequenos de la serie growth-*. El prompt recomendado es un unico turno de usuario con dos espacios tras los dos puntos, usando el nombre del idioma y nunca el codigo ISO; el modelo responde con una etiqueta de idioma seguida de la traduccion.

## Capacidades

- Traduccion automatica de ingles a 124 lenguas africanas, con etiquetado por nombre de idioma.
- Condicionamiento por etiqueta de idioma de un solo token (`<iso>`), lo que simplifica el enrutado multilingue.
- Generacion de texto autoregresiva estandar (hereda la capacidad del modelo base Gemma 3 270M IT).
- Variante cientifica especializada en terminologia cientifica via AfriScience-MT.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta disenado para traduccion.
- Capacidades multilingues: 125 etiquetas, aunque solo en la direccion ingles a lengua africana.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en esta variante solo texto.

## Casos de uso

- Traduccion de documentacion tecnica a lenguas africanas de amplia difusion (swahili, yoruba, hausa, amharico, zulu): el modelo permite generar versiones localizadas de manuales y guias con un unico prompt por segmento, usando el nombre del idioma como condicionante.
- Localizacion de interfaces y contenido web: al tratarse de un modelo de 385M parametros, puede desplegarse en servidores modestos para traducir cadenas de UI y textos de marketing de forma masiva y con bajo coste por token.
- Atencion al cliente en lenguas locales: integrado en un pipeline de traduccion previa o posterior a un LLM mayor, permite atender consultas en lenguas como el pcm (nigero-criollo) o el twi sin depender de APIs comerciales que no las cubren.
- Investigacion en linguistica computacional de bajos recursos: las ramas de ablacion (sft, stage-a, stage-b1, experiments-*) permiten reproducir y comparar el efecto del RL frente al SFT puro sobre las mismas lenguas.
- Traduccion de contenido cientifico y educativo: la variante science-rl-final esta pensada para material divulgativo y articulos, apoyandose en el ajuste sobre AfriScience-MT.
- Generacion de corpus paralelos sinteticos: el modelo puede producir pares ingles-lengua africana para aumentar datos de entrenamiento de otros sistemas, con la cautela de validar la calidad por lengua.
- Prototipado rapido en entornos con GPU de consumo: su tamano permite iterar localmente antes de pasar a los modelos finales en produccion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| chrF++ FLORES+ devtest | 31,66 | 54 lenguas, decodificacion greedy (modelo general final) |
| AfriCOMET retenido | 0,628 | modelo general final |

No se han publicado en la informacion disponible resultados desglosados por lengua ni comparaciones con otros sistemas para los checkpoints archivados en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,8 GB solo para pesos (385M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes en produccion, A100 o H100 aportan mayor throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (ejemplo oficial con `dtype=torch.bfloat16`), vLLM (soportado segun la model card del modelo final), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). llama.cpp u Ollama no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-0.4B-translate-rl (este) | 385M | no disponible | Traduccion EN a 124 lenguas africanas, con RL | other (atribucion + terminos Gemma) | Hugging Face, ramas multiples |
| google/gemma-3-270m-it | 270M | no disponible | LLM generalista multilingue | Gemma Terms of Use | Hugging Face |
| BeardedMonster/gemma-3-385m-translate-best | 385M | no disponible | Version final del traductor general | other (atribucion + terminos Gemma) | Hugging Face |
| BeardedMonster/gemma-3-385m-science-translate-best | 385M | no disponible | Version final especializada en ciencia | other (atribucion + terminos Gemma) | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros traductores de lenguas africanas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un archivo de checkpoints intermedios: para uso normal deben emplearse los modelos finales, ya que las ramas archivadas no representan el mejor estado del entrenamiento.
- La traduccion es unidireccional (ingles a lenguas africanas); no se documenta soporte para la direccion inversa ni entre lenguas africanas.
- La rama long-rl se describe como poco fiable para documentos completos; la traduccion de textos largos no esta resuelta.
- La rama stage-g-weak-latest no aporto mejoras y no se recomienda.
- Riesgo de alucinacion y de traducciones inexactas en lenguas con pocos datos paralelos; el propio autor califica varias ramas como experimentales.
- Licencia: uso comercial permitido con atribucion obligatoria a "Translation models by Aletheia AI" y citacion del paper asociado; ademas aplican los Terminos de uso y la Politica de uso prohibido de Gemma 3.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre corpus paralelos, puede heredar sesgos de dominio y de registro de esas fuentes.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el prompt exige usar el nombre del idioma y dos espacios tras los dos puntos, y el modelo devuelve una etiqueta de idioma que debe eliminarse en postproceso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AletheiaAING/gemma-0.4B-translate-rl
- Modelo general final: https://huggingface.co/BeardedMonster/gemma-3-385m-translate-best
- Modelo cientifico final: https://huggingface.co/BeardedMonster/gemma-3-385m-science-translate-best
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
