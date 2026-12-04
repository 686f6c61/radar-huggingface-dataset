# dzannotti/Qwen4-35B-A3B-DFlash2-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-GGUF es una conversion a formato GGUF del modelo borrador (draft model) RadixArk/Qwen4-35B-A3B-Dflash2, desarrollado por RadixArk como componente auxiliar para decodificacion especulativa sobre el modelo objetivo Qwen4-35B-A3B del equipo Qwen. No se trata de un modelo de lenguaje autonomo, sino de un modelo auxiliar de 5 capas y aproximadamente 395 millones de parametros que predice tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la generacion sin alterar la distribucion de salida.

La relevancia de esta publicacion es fundamentalmente practica: permite ejecutar decodificacion especulativa con el esquema DFlash2 dentro del ecosistema llama.cpp, concretamente mediante el fork strix-llama.cpp. El autor de la conversion es dzannotti, que unicamente empaqueta los pesos originales en cuantizacion Q8_0 sin anadir modificaciones ni licencia propia.

Conviene subrayar que el repositorio tiene un alcance muy acotado: un unico fichero GGUF de unos 431 MB, sin model card extendida, sin datos de benchmarks y sin licencia declarada en origen. Su utilidad esta ligada a una version no fusionada de strix-llama.cpp, lo que lo convierte en una pieza experimental mas que en un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (draft) para decodificacion especulativa DFlash2, 5 capas |
| Parametros totales | 395.158.784 (aproximadamente 395 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: none-declared-upstream; el repositorio upstream no declara licencia) |
| Formato de pesos | GGUF (origen en safetensors BF16) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de 5 capas y 395 M de parametros, entrenado por RadixArk para el esquema DFlash2. En lugar de generar texto de forma autonoma, consume los estados ocultos (hidden states) que captura el modelo objetivo Qwen4-35B-A3B y produce propuestas de tokens que el modelo grande verifica. Este diseno es el que exige que el objetivo exponga sus estados internos, algo que las imagenes publicadas de strix-llama.cpp hasta la build b13672 no implementan.

La conversion a GGUF se realizo con el script convert_hf_to_gguf.py del fork strix-llama.cpp, en su variante con soporte para Qwen4 DFlash2, que todavia no esta fusionada en la rama principal, usando --outtype q8_0. La revision de origen de los pesos es cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7 (safetensors BF16). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Decodificacion especulativa: genera tokens candidatos para que el modelo objetivo Qwen4-35B-A3B los verifique, con el objetivo de reducir la latencia de inferencia.
- Integracion con strix-llama.cpp mediante el flag --spec-type draft-dflash.
- No es un modelo conversacional autonomo: no se ha disenado para responder prompts directamente.
- No dispone de tool calling, function calling ni capacidades de agente por si mismo.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo).
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B: desplegar el par objetivo-borrador en strix-llama.cpp para reducir la latencia por token en tareas de generacion larga, donde la decodificacion especulativa suele ofrecer mayores ganancias.
- Servicio de chat de baja latencia: usar el borrador para mantener tiempos de primera respuesta y de streaming competitivos en un asistente conversacional construido sobre Qwen4-35B-A3B.
- Generacion de codigo interactiva: en entornos de autocompletado o pair programming, donde la velocidad de decodificacion afecta directamente a la experiencia, el borrador permite verificar varios tokens por paso del modelo grande.
- Procesamiento por lotes de documentos largos: en pipelines de resumen o extraccion sobre textos extensos, la decodificacion especulativa amortiza el coste del modelo objetivo en secuencias de salida largas.
- Evaluacion comparativa de tecnicas de speculative decoding: el artefacto sirve para medir la tasa de aceptacion (acceptance rate) de DFlash2 frente a otros esquemas en un mismo hardware.
- Investigacion sobre decodificacion especulativa en llama.cpp: permite reproducir y analizar el comportamiento del fork strix-llama.cpp con soporte DFlash2 antes de su fusion en la rama principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan tasas de aceptacion, speedups ni metricas de calidad para este borrador.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,4 GB en Q8_0 (431 MB de fichero), adicional a la memoria que ocupe el modelo objetivo Qwen4-35B-A3B.
- El requisito dominante es el del modelo objetivo de 35B-A3B, que debe residir en memoria junto al borrador; el borrador en si cabe en cualquier GPU consumer.
- GPU recomendadas: dependen del objetivo; para el 35B-A3B se requieren aceleradores con VRAM suficiente (A100, H100, o configuraciones multi-GPU consumer), mientras que el borrador no impone restricciones adicionales.
- Cabe en GPU consumer: si, el borrador por si solo; el conjunto objetivo mas borrador depende del objetivo.
- Opciones de despliegue: strix-llama.cpp con soporte DFlash2 no fusionado (flag --spec-type draft-dflash). Las imagenes publicadas hasta b13672 no incluyen el soporte necesario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-GGUF (este) | 395 M (borrador) | no disponible | Draft para speculative decoding DFlash2 | other / sin licencia upstream | GGUF en HF, requiere strix-llama.cpp no fusionado |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395 M (borrador) | no disponible | Draft DFlash2 en safetensors BF16 | sin licencia declarada | safetensors en HF |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Modelo objetivo (generacion) | no disponible | HF |

No se dispone de informacion sobre otros borradores de decodificacion especulativa comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B y el soporte DFlash2 en strix-llama.cpp, el artefacto no es utilizable.
- Dependencia de codigo no fusionado: el soporte Qwen4 DFlash2 en strix-llama.cpp no esta en la rama principal y las builds publicadas hasta b13672 no lo incluyen, lo que limita la reproducibilidad.
- Licencia ambigua: el repositorio upstream no declara licencia y esta conversion tampoco anade ninguna; el uso comercial queda sin marco legal claro y el autor advierte que retirara el repositorio si RadixArk lo solicita.
- Sin datos de calidad: no hay benchmarks, tasas de aceptacion ni evaluaciones que permitan estimar la ganancia real de velocidad.
- Idiomas y contexto no documentados: cualquier limitacion linguistica o de ventana depende del modelo objetivo y no esta especificada aqui.
- Riesgo de alucinacion: no aplica directamente al borrador, pero la verificacion del objetivo determina la fidelidad de la salida final.
- Madurez: repositorio con cero descargas y cero likes, creado y actualizado el mismo dia, lo que sugiere un artefacto experimental sin validacion comunitaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/dzannotti/Qwen4-35B-A3B-DFlash2-GGUF
- Modelo base (borrador original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp con soporte DFlash2: https://github.com/halo-box/strix-llama.cpp
