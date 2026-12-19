# agbalu/Jugurtha-2-9B-MLX-4bit

## Resumen

Jugurtha-2-9B-MLX-4bit es la version cuantizada a 4 bits en formato MLX de Jugurtha-2-9B, un modelo de lenguaje causal de segunda generacion orientado a kabyle (taqbaylit, codigo `kab`, escritura latina) con razonamiento nativo en cadena de pensamiento. Lo desarrolla el usuario agbalu bajo la licencia AƔBALU Community Model License 1.0, y se presenta como un modelo fundacional "soberano" para una lengua minoritaria del norte de Africa.

El modelo base tiene 8.95B parametros segun la model card; esta variante lo cuantiza a 4 bits para ejecutarse de forma nativa en Apple Silicon (M1-M4) mediante el framework MLX, con una huella de memoria de aproximadamente 5.5 GB en RAM unificada. Soporta tres idiomas: kabyle, ingles y frances.

Su relevancia radica en combinar un modelo de casi 9B con un modo de razonamiento dual (thinking on/off) y un system prompt soberano en taqbaylit incrustado en la configuracion del tokenizador, lo que lo convierte en una pieza poco comun dentro del ecosistema de modelos para lenguas amaziges.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm); detalles internos no disponibles |
| Parametros totales | 8.95B (segun la model card del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base ofrece safetensors BF16 |
| Idiomas soportados | Kabyle (kab), ingles (en), frances (fr) |
| Licencia | AƔBALU Community Model License 1.0 (uso comercial bajo acuerdo aparte) |
| Formato de pesos | MLX safetensors (4-bit) |

## Arquitectura y entrenamiento

La model card describe el modelo como un causal-lm con razonamiento nativo en cadena de pensamiento ("native chain-of-thought reasoning") y un modo dual de razonamiento: con thinking activado, el modelo delibera internamente en taqbaylit antes de responder; con thinking desactivado, genera de forma conversacional directa. Esta variante concreta es una cuantizacion 4-bit del modelo base agbalu/Jugurtha-2-9B realizada para el framework MLX de Apple.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna (atencion, capas, dimensiones) mas alla de la etiqueta `causal-lm` y el tag `qwen3_5`. El system prompt soberano completo en taqbaylit esta incrustado en la configuracion del tokenizador.

## Capacidades

- Generacion de texto en kabyle (taqbaylit), ingles y frances.
- Razonamiento en cadena de pensamiento con modo dual: thinking encendido (deliberacion interna en taqbaylit) y thinking apagado (respuesta directa).
- Conversacion multi-turno mediante plantilla de chat estilo `im_start`/`im_end`.
- Capacidad de razonamiento aritmetico basico (la model card muestra un ejemplo con 25 x 4).
- Ejecucion local en Apple Silicon via MLX, con servidor HTTP incluido (`mlx_lm.server`).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Atencion al ciudadano en kabyle: el modelo puede mantener conversaciones en taqbaylit con un system prompt soberano ya integrado, adecuado para servicios publicos o asociaciones culturales que atiendan en lengua amazige.
- Traduccion kabyle-ingles y kabyle-frances: al cubrir los tres idiomas, sirve como puente para traducir documentacion o contenido comunitario en ambas direcciones.
- Asistente educativo local: al ejecutarse en un portatil Apple Silicon con ~5.5 GB de RAM unificada, permite desplegar un tutor en kabyle sin conexion a internet ni dependencia de la nube.
- Generacion de contenido cultural y divulgativo: redaccion de articulos, resenas o materiales didacticos en taqbaylit con razonamiento visible cuando se activa el modo thinking.
- Prototipado de aplicaciones de investigacion linguistica: util para experimentos de NLP sobre lenguas minoritarias, con el modo thinking como herramienta para inspeccionar la cadena de razonamiento en kabyle.
- Servidor local para desarrollo: `mlx_lm.server` expone el modelo como API compatible con chat web, util para demos y pruebas internas en entornos sin GPU dedicada.
- Chat de escritorio en macOS: integrable en aplicaciones nativas que consuman MLX, con baja huella de memoria frente a alternativas de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio agbalu/Jugurtha-2-9B para las evaluaciones completas (FLORES+, SIB-200, BPC), pero no incluye cifras en esta ficha.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 5.5 GB de RAM unificada para la cuantizacion 4-bit (dato de la model card).
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4; el modelo esta optimizado nativamente para MLX.
- Compatibilidad con consumer GPU: disenado para Macs con Apple Silicon; no se indica soporte para GPUs NVIDIA u otras.
- Opciones de despliegue: `mlx-lm` (API Python y CLI `mlx_lm.generate`) y `mlx_lm.server` para servidor HTTP local.
- Latencia y throughput: no disponibles; la model card menciona "alto throughput" de generacion de tokens sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Jugurtha-2-9B-MLX-4bit | 8.95B | No disponible | kab, en, fr | AƔBALU Community 1.0 | MLX 4-bit |
| Jugurtha-2-9B (base) | 8.95B | No disponible | kab, en, fr | AƔBALU Community 1.0 | safetensors BF16 |
| Alternativas para lenguas amaziges | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: uso gratuito solo para desarrollo personal no comercial, educacion, investigacion y uso comunitario. Cualquier uso empresarial, servicio de pago, trabajo para clientes o salida monetizada requiere un acuerdo comercial aparte con el autor.
- Terminos upstream: la licencia indica que tambien aplican los terminos del modelo upstream, lo que puede anadir restricciones no detalladas.
- Cobertura linguistica limitada a kab, en y fr; el rendimiento fuera de estos idiomas no esta documentado.
- Riesgo de alucinacion inherente a modelos de generacion de texto de este tamano; no hay evaluaciones publicadas de fiabilidad.
- Sesgos conocidos no documentados.
- Longitud de contexto no disponible, lo que dificulta planificar aplicaciones con ventanas largas.
- El modelo esta orientado exclusivamente a Apple Silicon via MLX; no es portable directamente a otros backends sin reconversion.
- El recuento de parametros de 8.95B proviene de la model card y no ha sido verificado de forma independiente.

## Enlaces

- Repositorio Hugging Face (variante MLX 4-bit): https://huggingface.co/agbalu/Jugurtha-2-9B-MLX-4bit
- Repositorio Hugging Face (modelo base): https://huggingface.co/agbalu/Jugurtha-2-9B
- Licencia del modelo: https://huggingface.co/agbalu/Jugurtha-2-9B-MLX-4bit/blob/main/LICENSE-MODEL
- Contacto comercial: mailto:abderahmane.ainouche.ai@gmail.com
