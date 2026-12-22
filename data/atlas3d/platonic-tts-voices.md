# Atlas3D/platonic-tts-voices

## Resumen

Atlas3D Platonic TTS Voices es un repositorio de cartuchos de voz (voice cartridges) en formato propietario `.kkvz` (cabecera `KKVZ0001`), publicados por Atlas3D como parte de su linea "Platonic Nodes" para ComfyUI. No se trata de un modelo de lenguajes ni de un modelo TTS completo, sino de un conjunto de pesos de voz cuantizados a 2 bits, sellados con SHA-256, distribuidos en cuatro "diales" de calidad (`00_compact`, `01_balanced`, `10_studio`, `11_lossless`), junto con un `PronunciationLedger` determinista de arranque.

El repositorio corresponde a la etapa 4 del proyecto (Exp 12 Alpha, con `t == 0` y `certifies_zero_unknowns: false`), lo que indica un estado experimental y no certificado. El dial `01_balanced` ocupa 2.934 bytes y, segun la model card, es 179 veces mas pequeno que la referencia con `min_cos=0.999919`; el dial `11_lossless` ocupa 482.666 bytes. La relevancia actual es limitada: el repositorio tiene 0 descargas y 0 likes, el tamano total es de 0,0 GB y no se documenta ningun modelo base ni arquitectura subyacente.

La licencia es MIT y el autor garantiza ausencia de pickle en todos los binarios (`.safetensors`, `.kkvz` o `.bullion`, con `allow_pickle=False`). No se proporciona informacion sobre idiomas, pipeline ni parametros del modelo generador de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cartuchos de voz `.kkvz`, cabecera `KKVZ0001`; no se especifica el modelo TTS subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (segun el titulo: "2-Bit .kkvz Cartridges"); cuatro diales: `00_compact`, `01_balanced`, `10_studio`, `11_lossless` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.kkvz` (cabecera `KKVZ0001`), `.safetensors`, `.bullion`; sin pickle (`allow_pickle=False`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo TTS que genera o consume estos cartuchos de voz. La model card unicamente describe el formato de empaquetado: ficheros binarios `.kkvz` con cabecera `KKVZ0001`, sellados con SHA-256 mediante un `manifest.json`, y una garantia de "Zero-Pickle" que restringe los formatos de pesos a `.safetensors`, `.kkvz` o `.bullion` con `allow_pickle=False`.

Los cuatro diales de calidad se diferencian por tamano: `00_pocket` (2.174 bytes), `01_balanced` (2.934 bytes), `10_studio` (13.040 bytes) y `11_lossless` (482.666 bytes). La model card afirma que `01_balanced` es 179 veces mas pequeno con `min_cos=0.999919`, pero no se documenta el modelo de referencia, el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento. Tampoco se describe ninguna innovacion tecnica de decodificacion o atencion.

## Capacidades

- Suministro de perfiles de voz para sintesis de voz (TTS) en el ecosistema ComfyUI, mediante la carpeta destino `platonic_voices`.
- Cuatro niveles de calidad/fidelidad seleccionables (`00_pocket`, `01_balanced`, `10_studio`, `11_lossless`).
- Paquete inicial de pronunciacion determinista (`starter_pronunciation_ledger.txt`, 256 bytes) para el `PronunciationLedger`.
- Verificacion de integridad mediante SHA-256 (`manifest.json`) y resumen de diales (`kkvz_dials_summary.json`).
- Carga segura sin pickle (`allow_pickle=False`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Integracion en ComfyUI como nodo de voz: los cartuchos se copian en la carpeta `platonic_voices` y se seleccionan desde el flujo de trabajo para sintetizar voz con el dial de calidad adecuado.
- Prototipado rapido con el dial `00_pocket` (2.174 bytes): permite probar voces en entornos con restricciones de almacenamiento o de ancho de banda, a costa de fidelidad.
- Produccion con el dial `01_balanced` (2.934 bytes): la model card reporta `min_cos=0.999919` frente a la referencia, lo que lo hace adecuado para pipelines donde el tamano del artefacto es critico.
- Renderizado de alta fidelidad con `10_studio` (13.040 bytes) o `11_lossless` (482.666 bytes): para casos donde la calidad de la voz prima sobre el peso del fichero.
- Control de pronunciacion: el `PronunciationLedger` de arranque permite fijar pronunciaciones deterministas de terminos concretos en el pipeline TTS.
- Auditoria de integridad en CI: el `manifest.json` con hashes SHA-256 permite verificar que los cartuchos desplegados no han sido alterados antes de usarlos en produccion.
- Despliegue en entornos con politicas estrictas de seguridad: la garantia de cero pickle (`allow_pickle=False`) facilita la carga de pesos en sandboxes sin riesgo de ejecucion arbitraria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es `min_cos=0.999919` para el dial `01_balanced` frente a la referencia, sin especificar la metrica completa ni el conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los cartuchos ocupan entre 2.174 bytes y 482.666 bytes, pero no se especifica el modelo TTS que los consume ni su huella de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (carpeta destino `platonic_voices`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (cartuchos de voz cuantizados para TTS en ComfyUI).

## Limitaciones y advertencias

- Estado experimental: la model card indica "Stage 4 (Exp 12 Alpha `t == 0`, `certifies_zero_unknowns: false`)", es decir, no certificado y con incognitas declaradas por el propio autor.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Formato propietario `.kkvz` (cabecera `KKVZ0001`): requiere herramientas o nodos especificos de Atlas3D para su carga; no es un formato estandar.
- No se documenta el modelo TTS subyacente, ni los idiomas soportados, ni el dataset de entrenamiento, lo que impide evaluar sesgos, alucinaciones o calidad real de la voz.
- La metrica `min_cos=0.999919` no viene acompanada del conjunto de evaluacion ni del modelo de referencia, por lo que no es verificable de forma independiente.
- Riesgo de sesgo y de alucinacion: no evaluable con la informacion disponible.
- Licencia MIT: permite uso comercial, pero al no documentarse la procedencia de los datos de entrenamiento no puede confirmarse que no existan restricciones adicionales sobre las voces generadas.
- La ausencia de pickle es una garantia de seguridad de carga, no de calidad ni de correccion del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/platonic-tts-voices
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
