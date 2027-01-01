# luxfi/zen7-cyber-35b-a3b-mlx-4bit

## Resumen

Zen 7 Cyber 35B-A3B (MLX 4-bit) es un modelo de lenguaje especializado en ciberseguridad defensiva y AppSec, empaquetado en formato MLX de 4 bits para ejecución en Apple Silicon. Lo publica el usuario `luxfi` como edición "Lux Network" (denominada "Lux Edition"), derivada mediante fine-tuning del paquete canónico `zenlm/zen7-cyber-35b-a3b-mlx-4bit`, que a su vez procede de la familia base `zenlm/zen7-35b-a3b`. El modelo original lo desarrollan Zen LM y Hanzo AI, con atribución a Zoo Labs Foundation, y su licencia es Apache-2.0.

Técnicamente es un transformer híbrido con mezcla de expertos (MoE): 40 capas, 8 expertos enrutados por token de entre 256 disponibles, una capa con "ple_layer_ids = [2]" y pesos de recurrencia ('loop weights') adicionales. La ventana declarada en la configuración es de 1.048.576 posiciones, cifra que la propia model card advierte que no garantiza calidad de recuperación a esa longitud. El paquete pesa 31,4 GB en 7 shards de safetensors más pesos auxiliares, con cuantización híbrida de 4 y 8 bits en grupos de 64.

Su relevancia ahora es acotada: se trata de un finetune de nicho publicado sin informe de benchmarks, con desajustes de integridad documentados entre el manifiesto de release y los checksums actuales, y sin usuarios que lo hayan descargado o valorado en el momento de la ficha. Resulta interesante por su enfoque en análisis defensivo, su cuantización para Apple Silicon y su propuesta de inferencia verificable on-chain en nodos L0/L1, pero debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (familia `qwen4_moe`), 40 capas, 8 de 256 expertos enrutados por token, pesos de recurrencia ('loop weights') y `ple_layer_ids = [2]` |
| Parametros totales | No disponible de forma verificada. El identificador comercial indica 35B totales y 3B activos, pero la model card advierte que el recuento de parámetros no está verificado |
| Parametros activos | No disponible de forma verificada (el nombre sugiere 3B-A3B) |
| Longitud de contexto | 1.048.576 posiciones según `config.json` (la card advierte que el límite de posición no establece calidad de recuperación) |
| Tipos de cuantizacion | 4 bits en 586 módulos indexados y 8 bits en 76 módulos, grupos de 64 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (7 shards, 31.391.799.481 bytes) + `extras/zen7_loop_weights.safetensors` (24.549.824 bytes); 8 archivos en total, 31.416.349.305 bytes |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE híbrida de 40 capas con enrutamiento disperso: 8 expertos activados por token sobre un total de 256. Incorpora una capa de tipo "ple" (`ple_layer_ids = [2]`) y un conjunto separado de pesos de recurrencia ('loop weights') de aproximadamente 24,5 MB, lo que apunta a un mecanismo de iteración de estados en el que las capas se reutilizan en bucle. La cuantización MLX mezcla 4 y 8 bits según el módulo (586 módulos a 4 bits, 76 a 8 bits, grupos de 64) para equilibrar huella de memoria y fidelidad numérica.

Sobre el entrenamiento no se publican detalles: no se indica número de tokens, composición del corpus, ni si hubo RLHF, DPO o supervisión específica. La model card solo identifica la relación de finetune respecto a `zenlm/zen7-cyber-35b-a3b-mlx-4bit` y menciona una etiqueta de release `v20261222-v2g-hardortho-a085`, además de 57 tensores fusionados en el paquete del especialista. Tampoco se documenta la "certificación en formato emparejado", que la propia card marca como no verificada. No hay informe de benchmarks adjunto a los pesos.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Especialización declarada en ciberseguridad defensiva y seguridad de aplicaciones (AppSec), según las etiquetas `cybersecurity` y `appsec`.
- Razonamiento de varios pasos implícito en el diseño MoE y en los pesos de recurrencia; no se documenta un "thinking mode" explícito ni etiquetas think.
- Multilingüe: solo inglés declarado.
- No se documentan soporte de tool calling, function calling ni capacidades de agente en la información disponible.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Distribución orientada a cómputo soberano: la card la describe para nodos L0/L1 de Lux Network, atestación post-cuántica e inferencia verificable on-chain.

## Casos de uso

- Revisión defensiva de código (SAST/DAST asistido): el modelo puede analizar fragmentos de código en busca de patrones de vulnerabilidad (inyección, deserialización insegura, gestión de secretos) y proponer parches en inglés. Es adecuado porque su fine-tune está etiquetado como AppSec y su licencia Apache-2.0 permite integrarlo en herramientas internas.
- Triage de alertas de seguridad: clasificar y resumir alertas de SIEM o IDS en inglés, con ventana de contexto larga (hasta 1.048.576 posiciones en teoría) para agregar múltiples registros, aunque la card advierte que la calidad de recuperación a esa longitud no está garantizada.
- Redacción de informes de vulnerabilidades y hardening: generar borradores de hallazgos, descripciones de CVE y recomendaciones de configuración segura a partir de notas técnicas del analista.
- Asistente local en estaciones macOS con Apple Silicon: gracias al empaquetado MLX de 4 bits y a la cuantización híbrida, puede ejecutarse en un portátil o Mac Studio sin depender de la nube, algo relevante para datos sensibles de seguridad.
- Evaluación de configuración de red y sistemas: responder preguntas sobre hardening de servicios, políticas de firewall o contenedores a partir de documentos aportados en el contexto.
- Cómputo distribuido con verificación de integridad: su orientación a nodos L0/L1 de Lux Network permite servir inferencia con comprobación de checksums SHA256 (incluido `SHA256SUMS` en el repo) y trazabilidad de release, aunque conviene verificar primero el desajuste de manifiesto documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que "No benchmark report for this package accompanies the weights". No debe asumirse ningún rendimiento en MMLU, HumanEval, GSM8K u otras pruebas sin mediciones propias.

## Requisitos de hardware

- El repositorio completo ocupa 31.416.349.305 bytes (≈ 31,4 GB); los pesos de safetensors suman 31.391.799.481 bytes (≈ 31,4 GB) en 7 shards.
- Al ser un paquete MLX, la ejecución está pensada para Apple Silicon (series M); no hay binarios GGUF ni vLLM documentados.
- VRAM/unified memory estimada: no disponible de forma verificada; por el tamaño del repo, se requiere memoria unificada del orden del tamaño total más el margen para KV cache y activaciones. No se infiere un valor exacto a partir del recuento de parámetros porque la card advierte que no está verificado.
- GPU recomendadas: no disponible. Al ser MLX, la recomendación natural es Apple Silicon (M-series); no hay datos para A100, H100 ni RTX 4090 en esta información.
- Cabida en consumer GPU: no determinada; depende de la memoria unificada del Mac.
- Opciones de despliegue: exclusivamente MLX (`library_name: mlx`) según la información disponible; no se documentan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Rendimiento |
|---|---|---|---|---|---|
| `luxfi/zen7-cyber-35b-a3b-mlx-4bit` | 35B-A3B (no verificado) | 1.048.576 según `config.json` | Apache-2.0 | Finetune de nicho, 0 descargas, 0 likes | Sin benchmarks publicados |
| `zenlm/zen7-cyber-35b-a3b-mlx-4bit` | Igual (canónico) | Igual | Apache-2.0 | Base del finetune | Sin datos en esta información |
| `zenlm/zen7-35b-a3b` | 35B-A3B | No disponible | No disponible | Base de la familia Zen 7 | No disponible |

No se dispone en la información proporcionada de modelos comparables fuera de la propia familia Zen 7, por lo que no se ofrecen cifras enfrentadas de rendimiento, contexto o latencia. Cualquier comparación con otros MoE de tamaño similar requeriría benchmarks propios.

## Limitaciones y advertencias

- No hay informe de benchmarks: cualquier afirmación de rendimiento en ciberseguridad o en otras tareas carece de respaldo empírico publicado.
- Desajuste de integridad: la model card indica que el manifiesto de release (`zen_release_manifest.json`) no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que impide vincular los archivos publicados con la etiqueta `v20261222-v2g-hardortho-a085`.
- La "certificación en formato emparejado" está marcada como no verificada.
- El recuento de parámetros no está verificado; los tamaños "35B" y "A3B" provienen del identificador comercial y no de una medición confirmada. No debe inferirse VRAM exacta a partir de él.
- El límite de 1.048.576 posiciones de contexto no garantiza calidad de recuperación a esa longitud; es una advertencia explícita del autor.
- Idiomas: solo inglés (`en`). No hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinación: usual en modelos de lenguaje; en dominios de seguridad, un hallazgo inventado (un CVE falso, un exploit inexistente) es especialmente costoso y requiere validación humana.
- Sesgos: no se documentan sesgos conocidos ni análisis de seguridad ofensiva; la falta de datos es una limitación en sí.
- Licencia: Apache-2.0 permite uso comercial y derivados con atribución y aviso; deben revisarse `LICENSE` y `NOTICE` del paquete canónico.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la ficha y creación/actualización recientes; el soporte de la comunidad y la evolución del proyecto son inciertos.
- Restricciones de formato: al ser MLX, no se puede desplegar directamente en servidores Linux con GPUs NVIDIA sin conversión a otro formato, conversión que no se documenta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luxfi/zen7-cyber-35b-a3b-mlx-4bit
- Modelo canónico: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Modelo base de la familia: https://huggingface.co/zenlm/zen7-35b-a3b
- Licencia: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/NOTICE
- Checksums SHA256: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
- Perfil de la CEO: https://www.linkedin.com/in/antje-worring/
- Perfil del CTO: https://www.linkedin.com/in/zeekay/
