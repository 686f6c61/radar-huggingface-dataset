# AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro

## Resumen

AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro es un derivado cuantizado del modelo de generacion de video texto-a-video Wan-AI/Wan2.1-T2V-1.3B, publicado por el usuario AEUPH. No es un modelo entrenado desde cero, sino un build de compresion de pesos denominado NC5-UE-Pro (2 % de super-aristas en FP16 sin recortar, masa en 4 bits empaquetada y un mecanismo de offload al usuario o a un canal remoto de borde). El repositorio ocupa 0,9 GB, frente a los 5,29 GB del modelo base, lo que supone una reduccion de 6,19x sobre 300 capas lineales del DiT.

Su relevancia practica reside en la reduccion de huella de memoria para inferencia de generacion de video, un dominio tradicionalmente dominado por modelos de varios gigas. La model card reporta una similitud coseno media de 0,995557 respecto al modelo original y una retencion de super-pesos atipicos de 1,000005, lo que sugiere que la cuantizacion preserva el comportamiento numerico del backbone Wan2.1-T2V-1.3B. La licencia es Apache 2.0 y el checkpoint se publica sin datos de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DiT, transformer de difusion) heredada de Wan2.1-T2V-1.3B, con pesos cuantizados NC5-UE-Pro |
| Parametros totales | 1.300 millones (1.3B, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NC5-UE-Pro: 2 % de super-aristas en FP16 sin recortar + masa en 4 bits empaquetada + offload de usuario / canal remoto de borde |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,9 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Wan2.1-T2V-1.3B, un transformer de difusion (DiT) para generacion de video a partir de texto con 1.300 millones de parametros. Sobre ese backbone, el build jinxai aplica una compresion NC5-UE-Pro que actua sobre 300 capas lineales del DiT: mantiene un 2 % de pesos "super-arista" en FP16 sin recortar, empaqueta la masa restante en 4 bits y delega parte del calculo al usuario o a un canal remoto de borde prioritario.

No se detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Tampoco se describe la innovacion de decodificacion especulativa ni tecnicas de atencion lineal. La innovacion tecnica destacable es la propia cuantizacion NC5-UE-Pro, con las metricas de fidelidad reportadas (similitud coseno media 0,995557 y retencion de super-pesos 1,000005).

## Capacidades

- Generacion de video texto-a-video (T2V) a partir de prompts en lenguaje natural, heredada de Wan2.1-T2V-1.3B.
- Compresion de memoria: 0,85 GB frente a 5,29 GB del modelo base, lo que facilita el despliegue en entornos con VRAM limitada.
- Preservacion numerica del backbone segun las metricas del autor (similitud coseno media 0,995557).
- Offload de usuario y canal remoto de borde prioritario mediante el endpoint MCP indicado en la model card.
- Integracion con el espacio "Universal AI Studio" y el agente "jinxai-nc5-ue-pro-agent-studio".
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de clips de video cortos en local: el modelo puede producir video texto-a-video desde un prompt en una GPU de consumo gracias a su huella de 0,85 GB, lo que permite prototipar sin depender de servicios en la nube.
- Prototipado rapido de ideas creativas: util para equipos de diseno que necesitan previsualizaciones de escenas antes de invertir en renderizado de mayor calidad.
- Despliegue en entornos con VRAM limitada: al reducir 6,19x el tamano del backbone, encaja en portatiles con GPU de gama media donde el Wan2.1-T2V-1.3B original no cabria comodamente.
- Pipelines de generacion de video por lotes en servidores modestos: la compresion permite ejecutar varias instancias en una sola GPU para tareas de generacion masiva de clips cortos.
- Integracion via MCP en agentes: el canal remoto de borde prioritario permite que un agente externo solicite generacion de video delegando parte del calculo, util en arquitecturas cliente-servidor.
- Educacion e investigacion: sirve como referencia para estudiar tecnicas de cuantizacion de DiT y su impacto en la fidelidad de la generacion de video, dado que el autor publica metricas de similitud coseno.
- Experimentacion con offload hibrido: el mecanismo UE (User-Offload / Edge-Remote) permite evaluar esquemas de computo distribuido entre cliente y borde en cargas de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de compresion y fidelidad de pesos:

| Metrica | Valor |
|---|---|
| Reduccion de tamano (raw a NC5-UE-Pro) | 6,19x (5,29 GB a 0,85 GB) |
| Capas DiT afectadas | 300 lineales |
| Similitud coseno media | 0,995557 |
| Retencion de super-pesos atipicos | 1,000005 (100 % sin recortar) |

## Requisitos de hardware

- VRAM estimada para inferencia: el peso comprimido ocupa 0,85 GB, por lo que la VRAM efectiva dependera del overhead de activaciones y del pipeline de difusion; no se especifica un valor concreto en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, dado que el checkpoint pesa 0,85 GB, es plausible en GPUs de consumo con 8 GB o mas de VRAM, aunque no se confirma en la model card.
- Opciones de despliegue: no se detallan frameworks compatibles (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; se menciona un canal MCP remoto y un espacio de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro | 1.3B (cuantizado a 0,85 GB) | no disponible | Similitud coseno 0,995557 respecto al base | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Wan-AI/Wan2.1-T2V-1.3B | 1.3B | no disponible | Modelo base de referencia | Apache 2.0 | Hugging Face |
| Otros modelos T2V de ~1.3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 4 bits con super-aristas en FP16 puede introducir degradaciones no capturadas por la similitud coseno media, especialmente en prompts atipicos o escenas complejas.
- No se han publicado evaluaciones cualitativas ni cuantitativas de la calidad del video generado (FVD, CLIP score, etc.).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria.
- El repositorio se creo y actualizo en diciembre de 2026; la informacion sobre mantenimiento futuro es no disponible.
- La dependencia de un canal remoto de borde (mcp.dubwarz.live) introduce un punto externo en el pipeline; su disponibilidad y politica de privacidad no estan documentadas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Wan2.1-T2V-1.3B puede tener condiciones adicionales que deben verificarse en su propia model card.
- No se especifica el formato de pesos, lo que complica la integracion directa con frameworks estandar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan21-t2v-1.3b-nc5-ue-pro
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Canal MCP remoto: https://mcp.dubwarz.live/MCP
- Universal AI Studio: https://dubwarz.live/ai/
- Space del agente: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
