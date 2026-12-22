# LiquidAI/LFM3-1.7B-DSpark

## Resumen

LFM3-1.7B-DSpark es un modelo borrador (drafter) de decodificacion especulativa desarrollado por LiquidAI para acelerar la inferencia de su modelo objetivo LFM3-1.7B. No es un modelo de proposito general, sino un componente auxiliar que propone secuencias de tokens que el modelo objetivo verifica en paralelo, reduciendo la latencia de generacion sin degradar la calidad de la salida.

Con 327,7 millones de parametros en BF16 y un backbone de 5 capas de atencion completa condicionadas por los estados ocultos del modelo objetivo, DSpark se presenta como alternativa a LFM3-1.7B-DFlash2 para dispositivos con menos capacidad de computo, como los chips Apple M4. Su relevancia actual radica en que la decodificacion especulativa se ha convertido en una tecnica estandar para desplegar modelos en el borde (edge) con latencias aceptables.

El modelo se publica bajo licencia LFM1.0 (marcada como "other" en el Hub) y su repo ocupa 0,7 GB, lo que facilita su distribucion junto al modelo objetivo en entornos de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 5 capas de atencion completa, condicionado por estados ocultos del modelo objetivo (capas 2, 6, 10, 18 y 22) |
| Parametros totales | 327,7 M (327.708.161) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (segun model card); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | LFM1.0 (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DSpark es un drafter de decodificacion especulativa con un backbone de 5 capas de atencion completa, `hidden_size=2048`, `intermediate_size=6144` con activacion SiLU, atencion GQA con 16 cabezas de atencion y 4 cabezas KV, y `head_dim=128`. La innovacion clave es que el drafter se condiciona en los estados ocultos del modelo objetivo LFM3-1.7B extraidos de las capas 2, 6, 10, 18 y 22, lo que le permite alinear sus predicciones con la representacion interna del modelo verificado.

Ademas del backbone, incorpora dos cabezas auxiliares: una cabeza Markov de rango 256 y una cabeza de confianza. El tamano de bloque de especulacion es 9. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre LFM3-1.7B.
- Aceleracion de inferencia sin degradacion de calidad en el modelo objetivo.
- Cabeza de confianza para estimar la fiabilidad de las predicciones del drafter.
- Cabeza Markov de rango 256 para modelar dependencias entre tokens propuestos.
- Diseno orientado a dispositivos con recursos limitados (Apple M4 y similares).
- No es un modelo de proposito general: no se le debe usar directamente para generacion de texto, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Inferencia local en portatiles con Apple Silicon: emparejado con LFM3-1.7B, DSpark reduce la latencia de generacion en chips M4 donde DFlash2 resulta demasiado costoso en computo.
- Despliegue en el borde (edge) con presupuesto de VRAM reducido: al ocupar solo 0,7 GB en BF16, el drafter cabe junto al modelo objetivo en GPUs de consumo.
- Servidores de baja latencia para generacion de texto en tiempo real: la decodificacion especulativa con bloque 9 permite verificar varios tokens por paso del modelo objetivo.
- Aplicaciones de chat interactivo en dispositivos moviles o embebidos: reduce el tiempo hasta el primer token y el tiempo por token en entornos con computo limitado.
- Pipelines de generacion por lotes en CPU/GPU modestas: al acelerar la decodificacion, mejora el throughput sin requerir hardware de gama alta.
- Evaluacion comparativa de tecnicas de speculative decoding: sirve como referencia para medir el impacto de DSpark frente a DFlash2 en distintas plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,7 GB en BF16 (327,7 M de parametros).
- VRAM total necesaria: la del drafter mas la del modelo objetivo LFM3-1.7B (no disponible en esta ficha).
- GPU recomendadas: el modelo esta disenado para dispositivos con menos computo, como Apple M4; no se especifican GPUs de datacenter.
- Cabe en GPU de consumo: si, en BF16 ocupa menos de 1 GB, por lo que cabe en cualquier GPU consumer moderna junto al modelo objetivo.
- Opciones de despliegue: no disponible en la informacion proporcionada; se menciona documentacion de LiquidAI sobre speculative decoding.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DSpark | 327,7 M | no disponible | Drafter especulativo para LFM3-1.7B | LFM1.0 | Hugging Face |
| LFM3-1.7B-DFlash2 | no disponible | no disponible | Drafter especulativo para LFM3-1.7B | LFM1.0 (familia LFM3) | Hugging Face |
| LFM3-1.7B | no disponible | no disponible | Modelo objetivo | LFM1.0 | Hugging Face |

DSpark y DFlash2 son alternativas dentro de la misma familia de drafters de LiquidAI: DFlash2 esta orientado a mayor computo y DSpark a dispositivos con menos recursos como Apple M4. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con LFM3-1.7B como modelo objetivo.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion no evaluable directamente, ya que la salida final la determina el modelo objetivo tras la verificacion.
- La licencia LFM1.0 (marcada como "other") puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio.
- No se dispone de informacion sobre longitud de contexto, cuantizaciones alternativas ni requisitos exactos de despliegue.
- El modelo es muy reciente (creado en diciembre de 2026) y cuenta con pocas descargas (8), por lo que su ecosistema y validacion comunitaria son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B
- Drafter alternativo: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Coleccion de drafters LFM3: https://huggingface.co/collections/LiquidAI/lfm3-drafters-6b23ec765c7b18808ac4f99a
- Documentacion sobre speculative decoding: https://docs.liquid.ai/lfm/key-concepts/speculative-decoding
- Blog: https://www.liquid.ai/blog/lfm3-dflash2
- Playground: https://playground.liquid.ai/
- Consola/API: https://console.liquid.ai/dashboard
- Paper referenciado (arXiv:2612.00514): no se proporciona URL directa en la informacion disponible.
