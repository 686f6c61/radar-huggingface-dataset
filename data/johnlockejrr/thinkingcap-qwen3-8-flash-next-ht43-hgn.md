# johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-ht43-HGN

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-ht43-HGN es una conversión de cuantización del fine-tune ThinkingCap-Qwen3.8-Flash-Next de BottleCap AI, que a su vez parte del modelo base Qwen3.8-Flash-Next. El resultado es un paquete de pesos en formato nativo Halogen `.hgn`, generado por el usuario johnlockejrr mediante la herramienta `bf16-to-hgn` 0.1.0 con el perfil HT43. No se trata de un modelo nuevo ni de un reentrenamiento: es una recompresión de los pesos BF16 originales bajo una política de cuantización propietaria.

La relevancia de esta ficha es acotada y muy específica. El paquete solo es utilizable dentro del runtime Halogen (halogen-flash-server), que carga el identificador `qwen3.8-flash-next-ht43`. No funciona en Transformers, vLLM ni llama.cpp, lo que lo excluye de la práctica totalidad de los pipelines estándar. Su interés se limita a quienes ya operan infraestructura Halogen y quieren el perfil HT43 en lugar del perfil v2 (I4R).

Arquitectónicamente hereda la estructura del modelo base: un transformer con mezcla de expertos (MoE) y capacidad de visión mediante una torre separada, además de decodificación especulativa con MTP embebido y una tabla n-gram auxiliar. El repo ocupa 109,7 GB, con un `model.hgn` de 53,66 GiB y una tabla n-gram de 47,68 GiB que es obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP embebido, torre de visión y tabla n-gram auxiliar (hereda la del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Perfil HT43: expertos enrutados HT4 en capas pares y HT3 en impares, mixers de hiperconexión Q8G64, política `bf16-hgn-ht43-rtn-nf4-signed-rms-trellis-v1` |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | Halogen `.hgn` nativo (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

Este paquete no implica entrenamiento alguno. Es una conversión de cuantización de los 131 shards safetensors en BF16 del modelo `bottlecapai/ThinkingCap-Qwen3.8-Flash-Next`, realizada con `bf16-to-hgn` 0.1.0 (build CUDA, `HGN_CUDA_ARCH=86`), perfil `ht43`, semilla 0, 8 hilos y `--ht-beam 128`. La verificación reportó `provenance_attested: true` con 1658 tensores de origen y 2349 de salida, sobre 109 716 035 228 bytes de payload.

La innovación técnica del perfil HT43 respecto al perfil v2 es doble: los expertos enrutados del tronco pasan de I4R a HT4 en capas pares y HT3 en capas impares (afectando a gate/up y down), y los mixers de hiperconexión suben de Q6G64 a Q8G64. Los expertos HT43 emplean escalas row-RMS firmadas por experto. El resto de componentes (tronco, MTP, visión y n-gram) mantiene la misma política de codec y layout que v2. El modelo base ThinkingCap es un post-entrenamiento de "pensamiento corto" sobre Flash-Next que, según el autor upstream, reduce los tokens de razonamiento un 38,5 % de media (rango 22–51 % por benchmark) a cambio de una caída de precisión de aproximadamente 89,8 % a 88,8 %.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento abreviado (etiquetas think), heredado del fine-tune ThinkingCap.
- Procesamiento de imagen mediante torre de visión opcional, activable con `HALOGEN_VISION_TOWER=1`.
- Decodificación especulativa mediante MTP embebido en `model.hgn` (sin fichero `mtp.hgn` separado).
- Aceleración por tabla n-gram (`qwen38-flash-next-ngram.hgn`), obligatoria y con hashes compartidos con otras conversiones Flash-Next del mismo autor.
- Servicio mediante API compatible con OpenAI en el puerto 8731 del contenedor halogen-flash-server.
- Soporte de tool calling a nivel de API, con recomendación de `--parallel 1` para evaluaciones greedy con `temperature: 0`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura Halogen existente: equipos que ya operan halogen-flash-server pueden montar este checkpoint como volumen de solo lectura y servir el perfil HT43 sin cambiar de runtime, aprovechando la reducción de tamaño del fichero principal frente al perfil v2 I4R.
- Evaluación comparativa de perfiles de cuantización: investigadores que midan la degradación de HT43 frente a v2 (I4R) y frente a la variante calibrada RCO pueden usar este paquete como una de las tres ramas del experimento, manteniendo idéntico el resto del stack.
- Razonamiento con presupuesto de tokens ajustado: el fine-tune ThinkingCap reduce el pensamiento un 38,5 % de media, lo que resulta adecuado para pipelines con latencia y coste por token sensibles donde una pérdida de ~1 punto de precisión sea aceptable.
- Procesamiento de documentos con imagen: con la torre de visión activada, el modelo puede recibir capturas o páginas escaneadas junto a texto, útil en extracción de datos de formularios o clasificación de documentos.
- Tool calling en agentes: la API compatible con OpenAI permite integrar el modelo en orquestadores de agentes que esperen ese contrato, con la salvedad de fijar `--parallel 1` en escenarios greedy para evitar inconsistencias.
- Reproducción de la cadena de conversión: el `conversion-manifest.json` y el `sha256sum.txt` permiten verificar la integridad de los tres payloads `.hgn` y auditar la procedencia de la cuantización en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico aportado por el autor upstream es agregado: ~38,5 % menos tokens de pensamiento (22–51 % por benchmark) con ~88,8 % frente a ~89,8 % de precisión del base. No hay desglose por benchmark ni mediciones de latencia o throughput para el perfil HT43.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el payload total ronda los 102 GiB, por lo que la inferencia requiere un acelerador con al menos esa capacidad de memoria, más overhead de runtime.
- GPU recomendadas: no disponibles en la información proporcionada. El build de conversión usó `HGN_CUDA_ARCH=86` (Ampere), y el ejemplo de ejecución emplea dispositivos `/dev/kfd` y `/dev/dri`, propios de ROCm (AMD), lo que sugiere soporte en ambas plataformas.
- GPU de consumo: no cabe en ninguna GPU de consumo actual; el tamaño del checkpoint excede la VRAM de cualquier tarjeta individual del segmento consumer.
- Opciones de despliegue: exclusivamente halogen-flash-server (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.19.1`) o un runtime Halogen equivalente con loader `qwen3.8-flash-next-ht43`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Perfil | Tamano repo | Runtime | Licencia |
|---|---|---|---|---|---|
| Este paquete (HT43) | `.hgn` | HT4/HT3 en expertos, Q8G64 mixers | 109,7 GB | Halogen (loader ht43) | qwen-community-license-1.0 |
| ThinkingCap v2 (I4R) | `.hgn` | I4R en expertos, Q6G64 mixers | no disponible (mayor fichero principal que HT43) | Halogen (loader v2) | qwen-community-license-1.0 |
| ThinkingCap calibrated RCO (v2) | `.hgn` | v2 con calibración de calidad | no disponible | Halogen (loader v2) | qwen-community-license-1.0 |
| ThinkingCap abliterated (v2) | `.hgn` | v2 sin capa de rechazo | no disponible | Halogen (loader v2) | qwen-community-license-1.0 |

Los tres paquetes hermanos comparten tabla n-gram y torre de visión (hashes idénticos); solo `model.hgn` difiere entre ellos. No se dispone de comparación con modelos de otros formatos o familias porque este paquete no es portable fuera de Halogen.

## Limitaciones y advertencias

- Incompatibilidad total con el ecosistema estándar: los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp ni Ollama. Cualquier evaluación debe hacerse dentro de Halogen.
- Riesgo de usar el loader equivocado: el autor advierte explícitamente de no emplear el loader v2/I4R con este paquete; debe confirmarse que la imagen del servidor acepta `qwen3.8-flash-next-ht43`.
- Dependencia obligatoria de la tabla n-gram: `qwen38-flash-next-ngram.hgn` (47,68 GiB) debe mantenerse junto al checkpoint; sin ella el modelo no funciona.
- Cuantización sin calibración: se usó la calidad por defecto, no `--quality calibrated`. La variante RCO calibrada existe como paquete separado y podría ofrecer mejor fidelidad.
- Degradación heredada del fine-tune: la reducción de tokens de pensamiento viene acompañada de una caída de precisión de aproximadamente un punto porcentual respecto al base.
- Sesgos y alucinaciones: no hay información específica en la documentación proporcionada; deben asumirse los del modelo base Qwen3.8-Flash-Next.
- Licencia: qwen-community-license-1.0 impone condiciones adicionales al uso comercial; debe revisarse el fichero LICENSE antes de desplegar en producción.
- Idiomas soportados: no declarados, lo que impide garantizar cobertura multilingüe sin evaluación propia.
- Madurez: 212 descargas y 1 like en el momento de la consulta; es un artefacto de conversión de un tercero, no una publicación oficial de BottleCap AI ni de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-ht43-HGN
- Modelo base (BF16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paquete hermano v2 (I4R): https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-HGN
- Paquete hermano RCO calibrado: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-rco-HGN
- Paquete hermano abliterated: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-abliterated-HGN
- Runtime halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Blog de BottleCap AI sobre ThinkingCap: https://bottlecapai.com/post/thinkingcap-qwen3-8-flash-next/
- Sitio de BottleCap AI: https://www.bottlecapai.com/
