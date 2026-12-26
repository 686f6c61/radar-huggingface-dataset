# karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw

## Resumen

VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw es una conversion cuantizada en formato GGUF v3 del modelo multimodal Hy4.1-flash-Abliterated, un transformer de arquitectura MoE de la familia Hunyuan (Tencent) cuyo linaje base es `tencent/Hy4.1-flash`. El autor de la conversion es el usuario de Hugging Face `karwin7664`, que aplica su propia receta de cuantizacion vectorial/lattice VTQ 1.0 a 5,1 bits por peso (bpw) y publica los pesos en 6 shards de alrededor de 18 GiB cada uno (103,5 GB en total).

El modelo base original ronda los 155.577 millones de parametros totales segun los metadatos del Hub, aunque al ser MoE solo se activa una fraccion por token (no disponible). La variante Abliterated indica que se han eliminado las direcciones de rechazo para desbloquear respuestas sin censura, y la conversion conserva la modalidad image-text-to-text, es decir, entrada de imagen y texto con salida de texto.

Su relevancia tecnica reside en dos puntos: permite ejecutar un MoE multimodal de 155 B en GPUs de gama profesional o consumer con motores especificos (CUDAXceed y sus forks por arquitectura, con soporte nativo para Volta, Turing, Ampere, Ada y Blackwell) y aporta verificación de integridad (SHA-256 por shard y comprobacion de cabeceras GGUF), algo poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), backbone MLA/dense en Q8_0 y embd/head en BF16 |
| Parametros totales | 155.577.737.805 (155,58 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 5,1 bpw (cuantizacion vectorial/lattice calibration-free, GGUF v3); backbone MLA/dense en Q8_0 y embd/head en BF16 |
| Idiomas soportados | ingles, coreano, chino simplificado, japones (en, ko, zh, ja) |
| Licencia | tencent-hy-license (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF v3 (6 shards, 103,55 GB / 96,44 GiB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Mixture of Experts (etiqueta `moe` y `hy_v4_flash`) con un backbone que en esta cuantizacion se conserva en Q8_0 para las capas MLA (multi-head latent attention) y densas, mientras que los tensores de embedding y cabeza de salida permanecen en BF16. La pipeline es `image-text-to-text`, por lo que integra un codificador visual combinado con el LLM MoE para recibir imagenes junto con texto.

No se dispone de informacion detallada sobre el dataset de entrenamiento, numero de tokens, proceso de RLHF/DPO ni innovaciones especificas del modelo original. La unica informacion operativa procedente de la model card es el procedimiento de cuantizacion: receta `convert_hy41_abliterated_vtq.py --mode tiers --tiers 5.1bpw --source-repo mazinb/Hy4.1-flash-Abliterated`, que produce una cuantizacion "calibration-free" mediante VTQ 1.0, un cuantizador vectorial/lattice sobre GGUF v3, junto con una verificacion independiente de cabeceras GGUF, alineamiento y escalas finitas de bloque.

Abliterated indica que el modelo base intermedio `mazinb/Hy4.1-flash-Abliterated` fue podado para eliminar direcciones de rechazo en el espacio de activaciones, de modo que el modelo puede responder a peticiones que normalmente se censuran.

## Capacidades

- Generacion de texto conversacional multilingue en ingles, coreano, chino y japones.
- Comprension de imagenes (`image-text-to-text`), con procesamiento conjunto de imagenes y texto en la entrada.
- Arquitectura MoE que activa una fraccion de los 155 B por token para mantener un coste por token inferior al de un modelo denso de igual tamano.
- Comportamiento sin censura (uncensored/abliterated) para casos de uso en ciberseguridad, investigacion de contenido sensible o generacion sin filtros de rechazo.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Ejecucion nativa en motores CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed).
- Soporte de tool calling, agentes y modo de razonamiento: no confirmado en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: con una ventana de contexto no disponible publicamente, la arquitectura MoE permite mantener conversaciones multi-turno con coste por token controlado; la cuantizacion a 5,1 bpw facilita desplegarlo en servidores con GPUs de gama profesional.
- Analisis multimodal de documentos y capturas: el pipeline image-text-to-text permite extraer informacion de imagenes (recibos, capturas, diagramas) y combinarla con texto en la respuesta.
- Generacion de codigo en pipelines de CI/CD: el formato GGUF y la compatibilidad con motores CUDAXceed permiten servir el modelo en entornos de produccion; conviene validar manualmente la calidad del codigo por ser una cuantizacion de 5,1 bpw.
- Asistentes de investigacion sin filtros de rechazo: el proceso de abliteration lo hace adecuado para analisis de contenido sensible (auditoria de seguridad, estudios de toxicidad) donde un modelo censurado se negaria a responder.
- Inferencia en hardware economico de datacenter: el soporte nativo en VoltaXceed/TuringXceed/AmpereXceed permite reutilizar GPUs antiguas (V100, T4, A100) que normalmente quedan fuera de los motores modernos.
- Chat multilingue en Asia oriental: los cuatro idiomas soportados (en, ko, zh, ja) cubren el mercado de Asia oriental para asistentes conversacionales y traduccion asistida.
- Evaluacion comparativa off-line: los checksums SHA-256 y el layout check documentados facilitan auditar la integridad del artefacto antes de usarlo en experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 96,44 GiB (103,55 GB) en disco por los pesos a 5,1 bpw; en VRAM se necesita espacio adicional para KV cache y activaciones, por lo que en la practica se requieren varios cientos de GB gestionados en multi-GPU o con offload.
- GPU recomendadas: configuraciones multi-GPU profesionales (A100 80 GB x2 o x4, H100 80 GB x2, L40S, RTX 6000 Ada, B200), ya que 155 B a 5,1 bpw no caben en una sola GPU consumer de 24 GB.
- GPU consumer: no cabe en tarjetas de gama consumer actuales (RTX 4090 de 24 GB, RTX 5090), salvo con offload parcial a RAM del sistema.
- Opciones de despliegue: motores CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed) indicados explicitamente en la model card; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw | 155,58 B (MoE) | no disponible | GGUF v3 (VTQ 1.0 5,1 bpw) | tencent-hy-license | Hugging Face, motores CUDAXceed |
| mazinb/Hy4.1-flash-Abliterated | no disponible | no disponible | safetensors | no disponible | Hugging Face |
| tencent/Hy4.1-flash | no disponible | no disponible | safetensors | tencent-hy-license | Hugging Face |

No se dispone de datos de rendimiento comparados ni de otros modelos cuantizados de la misma familia publicados por el autor en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5,1 bpw puede degradar la calidad en tareas sensibles a precision (matematicas, razonamiento largo), aunque el backbone MLA/dense se mantiene en Q8_0 y el embd/head en BF16.
- El proceso de abliteration puede aumentar el riesgo de alucinacion, respuestas inapropiadas o filtrado de instrucciones peligrosas; no es adecuado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Sesgos conocidos: no disponibles, pero al estar entrenado principalmente en en/ko/zh/ja puede tener un rendimiento inferior en castellano u otros idiomas.
- La licencia tencent-hy-license impone restricciones de uso comercial que conviene revisar antes de desplegar en produccion; la model card enlaza a `LICENSE` con 13.942 bytes.
- Con 0 descargas y 0 likes en el momento del analisis, la comunidad apenas ha validado el artefacto; conviene probar los checksums SHA-256 antes de servir el modelo.
- El soporte se limita al ecosistema CUDAXceed y sus forks; no hay integracion confirmada con vLLM, llama.cpp, Ollama ni TGI, lo que complica la adopcion en stacks estandar.
- No se dispone de informacion sobre la longitud de contexto maxima real, por lo que no se deben asumir ventanas largas sin medir.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw
- Modelo base intermedio: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo base original: https://huggingface.co/tencent/Hy4.1-flash
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
