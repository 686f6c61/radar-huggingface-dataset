# KRAFTON/Raon-1-mini-dflash2

## Resumen

Raon-1-mini-dflash2 es el modelo borrador (draft model) de decodificacion especulativa para Raon-1 mini, el modelo de lenguaje MoE de 30B-A4B desarrollado desde cero por KRAFTON AI. No es un modelo autonomo: su unica funcion es proponer tokens candidatos que el modelo objetivo Raon-1 mini verifica en paralelo, acelerando la generacion sin alterar la distribucion de salida. Se publica bajo licencia Apache 2.0 y esta pensado para desplegarse con vLLM.

El modelo objetivo, Raon-1 mini, emplea una arquitectura hibrida MoE con 25 capas (18 de Raon Delta Attention y 7 de Gated MLA), 28,8B parametros totales y 4,3B activos por token, con contexto nativo de 262.144 tokens. Este borrador, con 677,8 millones de parametros reales segun safetensors, esta afinado sobre esa base para maximizar la tasa de aceptacion de tokens especulativos.

La relevancia actual del artefacto es practica: la decodificacion especulativa es una de las tecnicas mas eficaces para reducir la latencia de inferencia en produccion, y disponer de un draft oficial afinado por el propio autor del modelo reduce el riesgo de degradacion de calidad respecto a borradores genericos. El repo ocupa 1,4 GB y acumula 1.214 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (modelo borrador para decodificacion especulativa; derivada de Raon-1 mini) |
| Parametros totales | 677.776.640 (segun safetensors) |
| Parametros activos | no disponible (el modelo objetivo activa 4,3B de 28,8B) |
| Longitud de contexto | no disponible para el borrador (el modelo objetivo soporta 262.144 tokens) |
| Tipos de cuantizacion | no disponible para el borrador (el modelo objetivo ofrece MXFP8 y NVFP4) |
| Idiomas soportados | no disponible en metadatos; el modelo objetivo entrena en coreano, ingles, japones, chino, espanol, frances y tailandes |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | vLLM |
| Tamano del repositorio | 1,4 GB |
| Modelo base | KRAFTON/Raon-1-mini (finetune) |
| Etiquetas | raon, dflash, speculative-decoding, qwen3 |

## Arquitectura y entrenamiento

El borrador hereda la familia arquitectonica del modelo objetivo, que combina 18 capas de Raon Delta Attention (RDA) con estado de tamano fijo y 7 capas de Gated MLA con cache KV de aproximadamente 8 KiB por token en BF16. La variante RDA desacopla las puertas de borrado y escritura de Kimi Delta Attention, y Raon-mHC reduce el coste computacional de las hyper-connections con restriccion de variedad de DeepSeek. El modelo usa 128 expertos enrutados con 6 activos mas 1 compartido, tamaño intermedio de experto de 1.088, activacion SiTU-GLU y codificacion posicional NoPE.

No se dispone de informacion sobre el dataset de entrenamiento del borrador, el numero de tokens utilizados en el afinado ni si se aplicaron tecnicas de RLHF o DPO. La model card solo indica que es un finetune de Raon-1-mini orientado a decodificacion especulativa (DFlash2) y que debe usarse conjuntamente con el modelo objetivo mediante el flujo de vLLM documentado por el autor.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que Raon-1 mini verifica, acelerando la generacion sin modificar la distribucion final.
- Integracion con vLLM: disenado para el flujo de despliegue del autor con el modelo objetivo.
- No es un modelo autonomo: no genera texto por si mismo ni debe usarse sin Raon-1 mini.
- No se documentan capacidades propias de tool calling, agentes, vision ni audio para el borrador.
- El modelo objetivo asociado soporta razonamiento con seis niveles de esfuerzo, tool calling, agentes y capacidades multilingues; el borrador hereda el rol de aceleracion de esas funciones.

## Casos de uso

- Servicio de chat de baja latencia: desplegar Raon-1 mini con este borrador en vLLM para reducir el tiempo hasta el primer token y el tiempo por token en conversaciones multi-turno.
- Atencion al cliente automatizada: el modelo objetivo gestiona contextos largos de hasta 262.144 tokens y el borrador acelera las respuestas en picos de trafico.
- Razonamiento con esfuerzo variable en produccion: usar los niveles de esfuerzo del modelo objetivo y el borrador para amortiguar el coste de los modos `high` y `max`.
- Generacion de codigo en pipelines de CI/CD: el modelo objetivo soporta tool calling y el borrador reduce la latencia en tareas de autocompletado y revision.
- Agentes multi-paso: el modelo objetivo soporta Hermes Agent, Pi y OpenCode; el borrador acelera las cadenas de llamadas a herramientas.
- Despliegue en VRAM limitada: combinar el modelo objetivo en NVFP4 (contexto completo de 256K en 20 GiB) con el borrador para mantener latencia baja en GPUs de gama profesional.
- Evaluacion comparativa de tecnicas de aceleracion: medir la tasa de aceptacion del borrador DFlash2 frente a alternativas genericas en cargas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del borrador en la informacion disponible. Los datos publicados corresponden al modelo objetivo Raon-1 mini: AIME 2026 96,7; HMMT Feb 2026 87,1; GPQA Diamond 86,0; MultiChallenge 64,9; BrowseComp Plus 55,9. No se dispone de cifras de tasa de aceptacion, speedup ni throughput del borrador.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 1,4 GB en BF16 segun el tamaño del repositorio; no se documentan formatos cuantizados del borrador.
- VRAM total: la del modelo objetivo mas la del borrador; con Raon-1 mini en NVFP4 el autor indica inferencia con contexto completo de 256K en 20 GiB.
- GPU recomendadas: no disponible de forma especifica; el modelo objetivo esta pensado para despliegues con vLLM en GPUs profesionales (A100, H100) y el borrador anade una carga marginal.
- GPU de consumo: no se confirma compatibilidad; el borrador es pequeno, pero el modelo objetivo de 28,8B condiciona el requisito real.
- Despliegue: vLLM es la opcion documentada; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el beneficio esperado es la reduccion de latencia por decodificacion especulativa, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| Raon-1-mini-dflash2 | 677,8M (borrador) | no disponible | Decodificacion especulativa para Raon-1 mini | Apache 2.0 |
| Raon-1 mini | 28,8B totales / 4,3B activos | 262.144 | Modelo objetivo MoE | Apache 2.0 |
| Borradores especulativos genericos | no disponible | no disponible | Decodificacion especulativa | variable |

No se dispone de datos de rendimiento comparativo entre borradores especulativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: usarlo sin Raon-1 mini produce resultados invalidos.
- No se documentan sesgos especificos del borrador; hereda los del modelo objetivo, con enfasis en coreano e ingles.
- Riesgo de alucinacion: no aplica de forma directa, ya que la verificacion la realiza el modelo objetivo.
- La calidad de la aceleracion depende de la tasa de aceptacion; no se publican metricas al respecto.
- Acceso restringido: la model card incluye un formulario de solicitud de acceso (gated), aunque la licencia es Apache 2.0.
- Uso comercial: permitido por Apache 2.0, sujeto a los terminos del modelo objetivo.
- No se documentan limitaciones de contexto o idioma propias del borrador.

## Enlaces

- Hugging Face: https://huggingface.co/KRAFTON/Raon-1-mini-dflash2
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Organizacion en Hugging Face: https://huggingface.co/KRAFTON
- Web de KRAFTON AI: https://krafton.ai/en/
- Playground de Raon-1 mini: https://raon-console.krafton.ai/playground/guest
- X de KRAFTON AI: https://x.com/Krafton_AI
- Discord de la comunidad: https://discord.gg/sDG7mmZPnc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
