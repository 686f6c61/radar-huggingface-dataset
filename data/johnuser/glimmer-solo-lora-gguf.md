# JohnUser/glimmer-solo-lora-gguf

## Resumen

`JohnUser/glimmer-solo-lora-gguf` es un adaptador LoRA en formato GGUF, convertido a partir del adaptador upstream de `oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX`. No es un modelo completo: es un delta de pesos que se aplica sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B` (el `adapter_config` original apunta a la variante `meta-models/Muse-Glimmer-1.5-30B-INT4`). Su propósito es habilitar la técnica SoloSpec de decodificación especulativa, una optimización de inferencia que acelera la generación de tokens sin necesitar un modelo draft independiente.

El adaptador tiene rango 64 y alpha 128 sobre los módulos de proyección de atención (`self_attn.{q,k,v,o}_proj`), y se distribuye como un único fichero `solo.gguf` de unos 235 MB con 416 factores LoRA en FP16. La arquitectura declarada es `muse-glimmer` y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

Es relevante ahora porque la decodificación especulativa se ha consolidado como una de las palancas más efectivas para reducir la latencia de inferencia en modelos grandes, y este adaptador permite aplicarla vía `llama.cpp` con `--lora` sobre un base de 30B, sin desplegar un segundo modelo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (modelo base); adaptador de tipo LoRA |
| Parametros totales | no disponible (el repositorio contiene un adaptador, no un modelo completo) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Factores LoRA en FP16 dentro de GGUF; cuantizaciones del base no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`solo.gguf`, 235.171.680 bytes, sha256 `56b2bef322a76d3a83532c21f7b5ff02b3a407eb322e1143a46becf5716b1683`) |

Metadatos adicionales del adaptador: rango LoRA r=64, alpha 128, módulos objetivo `self_attn.{q,k,v,o}_proj`, 416 factores FP16, orden Q/K verificado en conversión contra el fichero fuente `adapter_model.safetensors` (sha256 `5649a39f4abaa7f1f8c0b3e02d432c12f2d9bc432f60c07ff9568bd906299b6f`).

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo entrenado desde cero. La información disponible indica que el adaptador upstream fue entrenado por `oneiron-dev` en formato MLX (`Muse-Glimmer-1.5-30B-SoloSpec-MLX`) y posteriormente convertido a GGUF por `JohnUser`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica reside en la técnica SoloSpec de decodificación especulativa, que el adaptador habilita sobre el base `muse-glimmer`. En lugar de emplear un modelo draft separado, este enfoque aprovecha el propio modelo para proponer y verificar tokens candidatos, reduciendo la latencia por token generado. El adaptador afecta exclusivamente a las proyecciones de atención (Q, K, V y O), lo que es coherente con un ajuste orientado a mejorar la calidad de las predicciones especulativas en la atención. La conversión a GGUF preserva los 416 factores FP16 y verifica el orden Q/K para garantizar compatibilidad con `llama.cpp`.

## Capacidades

- Generación de texto sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B` mediante `llama.cpp` con la opción `--lora`.
- Aceleración de inferencia mediante decodificación especulativa (SoloSpec), reduciendo la latencia por token.
- Compatibilidad con el ecosistema `llama.cpp` (GGUF), lo que permite despliegue en CPU y GPU con backend estándar.
- El adaptador no añade capacidades nuevas por sí mismo: hereda las del modelo base (razonamiento, código, multilingüismo, tool calling, etc.), que no están documentadas en la información proporcionada.
- No se documentan capacidades de visión, audio, agentes ni modos de razonamiento explícito para este adaptador.

## Casos de uso

- Servicio de generación de texto de baja latencia: aplicar el adaptador con `llama.cpp --lora solo.gguf` sobre el base `muse-glimmer` reduce el tiempo por token gracias a la decodificación especulativa, adecuado para APIs interactivas donde la latencia percibida es crítica.
- Despliegue en entornos con presupuesto de memoria ajustado: al ser un adaptador de ~235 MB en lugar de un segundo modelo draft completo, permite acelerar la inferencia sin duplicar la huella de VRAM del modelo base.
- Integración en pipelines de `llama.cpp` existentes: se añade como fichero adicional al comando de arranque, sin cambios en el código de aplicación ni en el formato de salida.
- Evaluación de técnicas de decodificación especulativa: útil para investigadores que quieran comparar SoloSpec frente a decodificación especulativa clásica con modelo draft sobre el mismo base.
- Prototipado en estación de trabajo con GPU consumer: al no requerir un segundo modelo en memoria, encaja en configuraciones donde el base de 30B ya consume casi toda la VRAM disponible.
- Reproducibilidad de conversiones MLX a GGUF: el repositorio documenta hashes de origen y destino, lo que sirve como referencia para validar pipelines de conversión de adaptadores LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa ~235 MB en disco y se carga en memoria adicional junto al modelo base; no se dispone de estimación de VRAM del base en la información proporcionada.
- El modelo base es de 30B según su nombre (`Muse-Glimmer-1.5-30B`), pero no se documentan requisitos de VRAM ni cuantizaciones disponibles del base.
- GPU recomendadas: no disponible. Por el tamaño nominal del base (30B), cabría esperar necesidad de GPU de gama alta (A100, H100) o cuantización agresiva para consumer, pero esto no está confirmado en la información.
- Despliegue: `llama.cpp` con `--lora solo.gguf` sobre un base `muse-glimmer` compatible. Otras opciones (vLLM, TGI, Ollama) no están documentadas para este adaptador.
- Latencia y throughput: no disponible. La finalidad declarada del adaptador es reducir la latencia mediante decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `JohnUser/glimmer-solo-lora-gguf` | Adaptador LoRA GGUF | no disponible (base 30B) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| `oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX` | Adaptador LoRA MLX (upstream) | no disponible (base 30B) | no disponible | no disponible en la información | Hugging Face |
| `meta-models/Muse-Glimmer-1.5-30B` | Modelo base | 30B (según nombre) | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere el base `muse-glimmer` compatible y no funciona por sí solo.
- El `adapter_config` original apunta a `meta-models/Muse-Glimmer-1.5-30B-INT4`, mientras que la model card cita `meta-models/Muse-Glimmer-1.5-30B`; conviene verificar la variante exacta del base antes de desplegar.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de que la conversión funcione correctamente en producción.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas del base ni del adaptador.
- La licencia Apache 2.0 se declara en el repositorio, pero no se detallan restricciones adicionales del base `muse-glimmer` que podrían afectar al uso comercial combinado.
- El orden Q/K se verificó en conversión, pero no se aportan pruebas de que la decodificación especulativa produzca exactamente las mismas salidas que la inferencia sin adaptador.
- No hay información sobre cuantizaciones del base compatibles con `llama.cpp` para este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JohnUser/glimmer-solo-lora-gguf
- Adaptador upstream (MLX): https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
