# eloperadorcosmico/QWEN4-35b-A3B-mxfp4-AB-QD-GGUF

## Resumen

QWEN4-35b-A3B-mxfp4-AB-QD-GGUF es una cuantización GGUF personalizada de la arquitectura Mixture-of-Experts Qwen3.5-35B-A3B, publicada por el usuario eloperadorcosmico. El paquete aplica una cuantización dinámica híbrida que combina MXFP4 (Microscaling FP4, 4 bits) en las capas de expertos feed-forward con precisión alta (Q8_0/BF16) en atención, router y embeddings, además de una intervención de "abliteration" que neutraliza las direcciones de rechazo mediante steering de activaciones.

El modelo conserva la estructura MoE del base: 35 000 millones de parámetros nominales con aproximadamente 3000 millones activos por token, lo que permite velocidades de generación propias de un modelo pequeño con la profundidad de conocimiento de uno grande. La variante está purgada de tensores multimodales ("de-modalized") para operar como motor exclusivamente textual, y está optimizada para rotación dinámica de expertos (expert offloading) entre VRAM y RAM del sistema en llama.cpp.

Es relevante para desarrolladores que quieran ejecutar un MoE de 35B en hardware de consumo mediante descarga selectiva de expertos a CPU, con licencia Apache 2.0. El repositorio tiene 42,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con router de expertos |
| Parametros totales | 56.376.690.560 (dato real de safetensors del base); nominalmente etiquetado como 35B |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 32 768 tokens (configurado en los ejemplos de llama.cpp; máximo nativo no disponible) |
| Tipos de cuantizacion | MXFP4 en expertos FFN; Q8_0/BF16 en atención, router y embeddings; esquema dinámico híbrido |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 42,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con enrutamiento por token: cada token activa un subconjunto de expertos feed-forward (~3B parámetros activos de los 35B nominales). El paquete GGUF no reentrena el modelo; parte de Qwen/Qwen3.5-35B-A3B y aplica tres transformaciones: cuantización dinámica híbrida, abliteration y eliminación de proyectores multimodales.

La cuantización dinámica preserva en alta precisión (Q8_0/BF16) las capas de atención (attn_q, attn_k, attn_v, attn_output), el router y los embeddings, para mantener decisiones de enrutamiento estables y coherencia semántica en contextos largos. Los expertos FFN (ffn_*_exps) se cuantizan a MXFP4, reduciendo la huella por experto y el tráfico PCIe durante la rotación CPU↔GPU. La abliteration neutraliza direcciones ortogonales de rechazo mediante intervención sobre activaciones, según declara el autor. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones multi-turno.
- Razonamiento analítico multi-paso, según declara el autor tras la abliteration.
- Programación y generación de código.
- Soporte de contexto largo (hasta 32 768 tokens en la configuración de ejemplo).
- Capacidades multilingües limitadas a español e inglés.
- Ejecución con rotación dinámica de expertos (offloading CPU↔GPU) en llama.cpp.
- Compatible con Flash Attention (-fa) y descarga selectiva de expertos por regex (-ot).
- Compatible con endpoints (tag endpoints_compatible).
- Sin capacidades multimodales: los tensores de visión/audio fueron eliminados (text-only).

## Casos de uso

- Asistente de código en estación de trabajo: con 6-16 GB de VRAM y 48-64 GB de RAM, el modelo rota expertos MXFP4 desde RAM y permite autocompletado y revisión de código en local sin depender de la nube.
- Atención al cliente automatizada: la ventana de 32 768 tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de soporte inyectada en el contexto.
- Generación de documentación técnica bilingüe (es/en): el soporte nativo de ambos idiomas facilita la traducción y redacción de manuales y guías.
- Procesamiento de contratos o informes largos: el contexto de 32K y la atención en alta precisión permiten resumir y extraer cláusulas de documentos extensos.
- Servidor de inferencia local con llama-server: el modo híbrido parcial (primeros bloques de expertos en GPU) ofrece un endpoint compatible con APIs para integrar en herramientas internas.
- Prototipado de agentes y pipelines de razonamiento: la baja activación por token (~3B) mantiene latencias aceptables en hardware modesto para tareas de varios pasos.
- Investigación sobre abliteration y cuantización MoE: sirve como referencia para estudiar el efecto de MXFP4 en el enrutamiento de expertos y la estabilidad semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6-16 GB para modo rotación de expertos (tronco de atención, router y caché KV en VRAM; expertos en RAM); 16-24 GB para modo híbrido parcial; 48 GB o más para carga completa en GPU.
- RAM del sistema: 48-64 GB recomendados para el modo de rotación de expertos.
- GPU recomendadas: RTX 4090 (24 GB) para modo híbrido parcial; A100/H100 (40-80 GB) para carga completa; GPUs de 6-16 GB (por ejemplo, RTX 3060/4060 Ti/4070) para modo rotación.
- Cabe en GPU de consumo: sí, con offloading de expertos a RAM; no cabe completo en GPUs de menos de 48 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con soporte CUDA; Flash Attention; descarga selectiva de expertos con -ot.
- Latencia y throughput: no disponibles de forma medida; el autor afirma que la baja tasa de activación (~3B) mantiene velocidad alta incluso con rotación de expertos, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| QWEN4-35b-A3B-mxfp4-AB-QD-GGUF | ~35B / ~3B | 32 768 (config.) | Apache 2.0 | GGUF | Abliterado, text-only, MXFP4, offloading |
| Qwen/Qwen3.5-35B-A3B (base) | ~35B / ~3B | no disponible | Apache 2.0 | safetensors | Modelo original sin abliterar ni cuantizar |
| Qwen2.5-32B (denso) | 32B / 32B | no disponible | Apache 2.0 | safetensors, GGUF | Denso, sin offloading de expertos; mayor coste por token |

## Limitaciones y advertencias

- La abliteration elimina rechazos, lo que puede aumentar la probabilidad de generar contenido inapropiado o inseguro; requiere filtros adicionales en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- La cuantización MXFP4 en expertos puede degradar ligeramente la calidad frente al modelo base en precisión completa; no hay mediciones publicadas.
- Idiomas limitados a español e inglés; el rendimiento en otros idiomas no está garantizado.
- El contexto máximo nativo del modelo base no se especifica; los 32 768 tokens son la configuración de ejemplo, no necesariamente el límite arquitectónico.
- El repositorio no registra descargas ni validación de la comunidad; la calidad del empaquetado no está contrastada de forma independiente.
- El uso comercial está permitido por Apache 2.0, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado.
- El rendimiento depende críticamente del ancho de banda PCIe y de la RAM del sistema en modo offloading; no hay cifras de latencia publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/eloperadorcosmico/QWEN4-35b-A3B-mxfp4-AB-QD-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
