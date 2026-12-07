# n0social/welles

## Resumen

Welles es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario n0social. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango que se aplican sobre Qwen3-8B para especializarlo en prosa de formato largo y escritura de guiones cinematograficos con un registro estilistico inspirado en Orson Welles: oratorio, cinematografico y deliberado. El autor lo describe explicitamente como "no un chatbot, un escritor".

El adaptador resuelve un problema concreto: conseguir que un modelo generalista de 8B mantenga una voz autoral consistente en tareas de escritura creativa sin necesidad de reentrenar el modelo completo. Para ello define una interfaz de "desk voice" con tres comandos (WRITE, REWRITE y CONTINUE) que orientan la generacion hacia prosa nueva, reescritura de un pasaje o continuacion de una escena.

Es relevante ahora por su enfoque minimalista y reproducible: se entreno con QLoRA de 4 bits en una unica GPU Tesla T4 de 16 GB de Google Colab, con solo 488 ejemplos de chat y 2 epocas, lo que lo convierte en un ejemplo practico de ajuste fino de bajo coste sobre un modelo publico con licencia Apache 2.0. El repositorio es muy pequeno (0.0 GB) y acumula 35 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | No disponible (adaptador; el base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso max_length 512 |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; el adaptador se distribuye en safetensors (fp32 en las actualizaciones LoRA) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de la familia Qwen3. La configuracion LoRA es r=8, alpha=16 y dropout 0.05, con entrenamiento QLoRA en 4 bits NF4 y calculo en float16, mientras que las actualizaciones de los pesos LoRA se mantienen en fp32. Se uso perdida solo sobre el turno del asistente (assistant_only_loss) sobre mensajes de chat, de modo que el modelo aprende completaciones y no las cabeceras del usuario. Un system prompt define la voz de escritorio.

El conjunto de datos actual consta de 488 ejemplos de chat que mezclan material de estilo "Welles desk" con supervision de estilo guion (ejecucion v2 en Colab). El entrenamiento fue de 2 epocas, aproximadamente 58 pasos de optimizador con grad_accum=16 y max_length 512, realizado en una Tesla T4 de 16 GB. Existe una version v1 anterior (1 epoca, 58 pasos, max_length 1024, mezcla de LongWriter cap y material de estilo) que el autor considera superada por el adaptador actual para las tareas WRITE/REWRITE/CONTINUE. No se documentan innovaciones como decodificacion especulativa ni atencion lineal; la model card recomienda desactivar el modo thinking de Qwen3 (enable_thinking=False) para mantener el modelo en modo escritura.

## Capacidades

- Generacion de prosa de formato largo en un registro oratorio y cinematografico inspirado en Orson Welles.
- Escritura y continuacion de escenas con supervision de estilo guion.
- Reescritura ("restaging") de pasajes manteniendo la sustancia pero cambiando la puesta en escena.
- Continuacion de escenas a partir de las ultimas lineas sin reiniciar el texto.
- Interfaz de escritorio mediante cabeceras WRITE, REWRITE y CONTINUE en el turno de usuario.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Escritura de ensayos y narracion con voz autoral: el adaptador genera prosa en un registro retorico y escenico concreto, util para columnas, piezas de opinion o narraciones que requieran un tono deliberado y cinematografico.
- Redaccion de guiones y escenas: la mezcla de supervision de estilo guion permite generar dialogos y descripciones de escena con ritmo escenico, adecuado para borradores de cortometrajes o ejercicios de escritura.
- Reescritura editorial: el comando REWRITE permite reformular pasajes planos manteniendo la sustancia, util en flujos de edicion donde se busca elevar el registro sin cambiar el contenido.
- Continuacion de escenas en talleres de escritura: el comando CONTINUE extiende un texto a partir de sus ultimas lineas, lo que sirve para ejercicios de escritura colaborativa o para desbloquear bloqueos creativos.
- Generacion de material de estilo para doblaje o locucion: dado el registro oratorio, puede producir textos pensados para ser leidos en voz alta, como piezas radiofonicas o narraciones documentales.
- Prototipado de asistentes de escritura especializados: al ser un adaptador pequeno sobre un modelo publico, se puede integrar en herramientas internas de escritura creativa con un system prompt fijo y las cabeceras de tarea, sin desplegar un modelo completo adicional.
- Investigacion sobre ajuste fino de bajo coste: sirve como caso reproducible de QLoRA en una T4 con 488 ejemplos, util para estudiar como influye el tamano del dataset y las epocas en la calidad estilistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al aplicar el adaptador sobre Qwen3-8B, los requisitos son los del modelo base, aproximadamente 16 GB en fp16 y en torno a 5-6 GB en cuantizacion de 4 bits, aunque estos valores no se confirman en la model card.
- GPU recomendadas: el autor entreno en una Tesla T4 de 16 GB; para inferencia del base en fp16 se requieren GPU con al menos 16 GB (T4, A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas si se cuantiza el base; en fp16 requiere 16 GB o mas.
- Opciones de despliegue: el ejemplo oficial usa transformers + peft con device_map="auto"; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Welles (n0social) | Adaptador LoRA sobre Qwen3-8B | No disponible (entreno a 512) | Prosa y guion con voz Welles | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | No disponible en la informacion proporcionada | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas de escritura creativa de 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Requiere mantener el system prompt y las cabeceras WRITE, REWRITE o CONTINUE; sin ellos el modelo base se impone y el estilo se diluye.
- Entrenado con max_length 512, por lo que los textos largos funcionan mejor por secciones.
- Solo 488 filas de entrenamiento, lo que implica calidad variable segun la tarea; el autor recomienda evaluar antes de usar en produccion.
- Es necesario desactivar el modo thinking de Qwen3 (enable_thinking=False) para mantener el modo escritura.
- Idioma limitado al ingles; no se documenta soporte de otros idiomas.
- Inspirado en el estilo retorico publico de Orson Welles; no es un clon literal ni un producto afiliado al patrimonio del autor.
- Riesgo de alucinacion y de sesgos heredados del modelo base Qwen3-8B, no evaluados en la model card.
- Uso fuera de alcance segun el autor: chatbot de atencion al cliente general, asesoramiento medico, legal o financiero, y suplantacion con fines de fraude o engano.
- Licencia Apache 2.0 para los pesos del adaptador, en la misma familia que Qwen3-8B; no se detallan restricciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/n0social/welles
- Codigo y prompts de evaluacion: https://github.com/n0social/welles
- Prompts de evaluacion: https://github.com/n0social/welles/blob/main/data/eval_prompts.json
- Preparacion de datos en Colab: https://github.com/n0social/welles (scripts/train.py, data/ingest/COLAB_PREP.md)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
