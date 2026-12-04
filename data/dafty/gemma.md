# Dafty/Gemma

## Resumen

Dafty/Gemma es un repositorio de Hugging Face que contiene una copia fijada (pinned copy) de un unico fichero del modelo Gemma 4 E2B en formato LiteRT-LM, distribuido originalmente por el colectivo litert-community de Google. No se trata de un modelo entrenado por el autor del repositorio, sino de una réplica inalterada del artefacto `gemma-4-E2B-it.litertlm` procedente del commit `2e12bfd869b2962984f97a1f2a26807316d534cc` del repositorio fuente, conservada para garantizar la disponibilidad de esa version concreta.

El modelo subyacente es Gemma 4 E2B en su variante instruida (it), de Google, empaquetado en el formato LiteRT-LM, un runtime de inferencia optimizado para despliegue en dispositivos (on-device) sobre la pila LiteRT de Google. El fichero pesa 2.588.147.712 bytes (aproximadamente 2,6 GB), lo que corresponde al peso del modelo en el formato empaquetado, no a los pesos en safetensors.

La relevancia de este repositorio es acotada: sirve como referencia reproducible de un artefacto binario concreto, con hash SHA-256 documentado, util para pipelines que necesitan una version inmutable del modelo. No aporta pesos nuevos, ni fine-tuning, ni configuracion adicional; es una copia de disponibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | no disponible (la nomenclatura E2B sugiere un modelo de la familia E2B de Gemma 4, sin cifra explicita) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto es un fichero LiteRT-LM empaquetado; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), 2.588.147.712 bytes, SHA-256 `181938105e0eefd105961417e8da75903eacda102c4fce9ce90f50b97139a63c` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) del modelo base Gemma 4 E2B it. La model card del repositorio Dafty/Gemma no incluye ninguna descripcion tecnica del modelo subyacente: se limita a documentar la procedencia del fichero, su tamano y su hash.

Lo unico verificable es el formato de distribucion: LiteRT-LM, un runtime de Google para ejecutar modelos de lenguaje en dispositivos locales (moviles, portatiles, edge) sobre la pila LiteRT. El artefacto es una copia byte a byte del fichero original del repositorio `litert-community/gemma-4-E2B-it-litert-lm`, sin modificacion alguna, segun declara el autor.

## Capacidades

- No se detallan capacidades especificas en la informacion proporcionada.
- El modelo base es una variante instruida (`-it`), lo que implica capacidad de seguir instrucciones, pero no se documentan tareas concretas.
- No se confirma soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se confirman capacidades multilingues ni idiomas cubiertos.
- No se confirma modo thinking, vision ni audio.
- El formato LiteRT-LM sugiere orientacion a inferencia on-device, pero no se especifican las funciones habilitadas.

## Casos de uso

- Distribucion reproducible de artefactos: el repositorio permite fijar una version exacta del fichero LiteRT-LM mediante su hash SHA-256, util en pipelines de integracion que requieren inmutabilidad del binario.
- Inferencia on-device en aplicaciones moviles: al estar en formato LiteRT-LM, el artefacto esta pensado para ejecutarse en dispositivos locales a traves de la pila LiteRT, aunque no se detallan los requisitos.
- Pruebas de integracion de runtime: sirve como fichero de referencia para validar que una version concreta del runtime LiteRT-LM carga correctamente el modelo.
- Archivado a largo plazo: al ser una copia fijada, protege contra la desaparicion o modificacion del artefacto original en el repositorio de origen.
- Verificacion de integridad: el hash documentado permite comprobar que el fichero descargado coincide con el original.
- Base para experimentacion con modelos pequenos en entornos con recursos limitados: el tamano de 2,6 GB sugiere un modelo compacto, aunque no se confirman los requisitos reales de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato LiteRT-LM apunta a despliegue on-device, pero no se detallan los aceleradores soportados.
- Opciones de despliegue: runtime LiteRT-LM (formato nativo del artefacto); no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el fichero no esta en formato GGUF ni safetensors.
- Latencia y throughput estimados: no disponible.
- Tamano del artefacto: 2.588.147.712 bytes (unos 2,6 GB), dato que orienta sobre el almacenamiento necesario pero no sobre la memoria de trabajo en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dafty/Gemma (copia de Gemma 4 E2B it) | no disponible | no disponible | LiteRT-LM | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it (original) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (referenciado como base) |
| litert-community/gemma-4-E2B-it-litert-lm (fuente) | no disponible | no disponible | LiteRT-LM | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones tecnicas suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no aporta informacion tecnica sobre el modelo subyacente: arquitectura, contexto, idiomas y capacidades quedan sin documentar.
- Al ser una copia de un unico fichero, no incluye tokenizador, configuracion ni otros artefactos necesarios para un uso completo fuera del runtime LiteRT-LM.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben evaluarse sobre el modelo base original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base original de Google, ya que la licencia del artefacto empaquetado puede heredar condiciones adicionales no reflejadas en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion (2026-12-03) y actualizacion (2026-12-03) figuran en el futuro respecto a la fecha habitual de consulta; conviene verificar la coherencia temporal de los metadatos.
- No se confirma que el artefacto funcione fuera de la pila LiteRT-LM; no es directamente utilizable con runtimes habituales como llama.cpp o vLLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dafty/Gemma
- Repositorio fuente del artefacto: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Modelo base referenciado: https://huggingface.co/google/gemma-4-E2B-it
