# BeardedMonster/gemma-3-1b-translate-rl

## Resumen

`gemma-3-1b-translate-rl` es un repositorio de archivo publicado por el usuario BeardedMonster (Aletheia AI) que conserva checkpoints intermedios de un traductor automatico ingles → lenguas africanas construido sobre `google/gemma-3-1b-it`. No es un modelo listo para produccion: la rama `main` solo contiene el README, y cada rama (`latest-m1`, `dpo-trial`) alberga un conjunto de pesos distinto de una fase temprana del entrenamiento. El autor recomienda usar el modelo final `BeardedMonster/gemma-3-1b-translate-best` para cualquier uso real.

El modelo cubre 125 etiquetas de idioma africano (una por lengua, codificadas como un unico token `<iso>`), con traduccion exclusivamente en la direccion ingles → lengua africana. El pipeline de entrenamiento combina SFT sobre datos paralelos e instruccionales y un ajuste posterior con RL (GRPO) usando una recompensa de estimacion de calidad sin referencia. El modelo final reporta chrF++ 35,28 en FLORES+ devtest (54 idiomas, decodificacion greedy) y AfriCOMET 0,681 (40 idiomas).

Su relevancia es doble: por un lado, documenta una receta reproducible de adaptacion de un modelo pequeno (1B) a un espacio linguistico de muy baja recursos; por otro, expone publicamente checkpoints intermedios y un ensayo de preference tuning (DPO) que normalmente no se publican, lo que facilita la reproducibilidad y el estudio del efecto del RL en traduccion de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajustado sobre `google/gemma-3-1b-it` |
| Parametros totales | 1B (heredados del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 3 1B) |
| Tipos de cuantizacion | no disponible en la model card; pesos en bfloat16 en el ejemplo de carga |
| Idiomas soportados | 125 etiquetas de lengua africana mas ingles como origen; 20 etiquetas sin datos de SFT |
| Licencia | `other` (commercial-use-with-attribution): uso comercial permitido con atribucion a "Translation models by Aletheia AI" y citacion del paper; sujeto ademas a Gemma Terms of Use |
| Formato de pesos | safetensors (carga via `transformers`, `AutoModelForCausalLM`); repo de 16,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de aproximadamente 1B de parametros. Sobre esa base se anaden 125 etiquetas de idioma de un solo token (`<yor>`, `<ibo>`, `<nso>`, etc.) que el modelo emite al inicio de la respuesta para indicar la lengua destino. El entrenamiento se estructura en tres fases segun la model card: (1) extension del vocabulario con las etiquetas de lengua, (2) SFT sobre datos paralelos y de instrucciones ingles → lengua africana, y (3) RL con GRPO empleando una recompensa de estimacion de calidad sin referencia (reference-free quality-estimation reward), es decir, sin un modelo de referencia para calcular KL.

El repositorio de archivo contiene dos ramas de pesos: `latest-m1`, un checkpoint posterior de la misma ejecucion de RL que el modelo final pero no evaluado por separado, y `dpo-trial`, que contiene dos modelos (`modelA/` y `modelB/`) de un ensayo de preference tuning (DPO) que el autor describe como experimental y no recomendado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni hiperparametros del RL.

## Capacidades

- Traduccion automatica ingles → 125 lenguas africanas, con etiqueta de idioma explicita al inicio de la salida.
- Soporte de prompt conversacional de un solo turno de usuario mediante `apply_chat_template`; el formato exige dos espacios tras los dos puntos y el nombre de la lengua (no el codigo ISO) en el prompt.
- Generacion determinista (greedy, `do_sample=False`) en el ejemplo de uso; no se documenta decodificacion especulativa ni modos de razonamiento.
- Capacidad multilingue de salida amplia: yoruba, hausa, ibo, suajili, zulu, xhosa, amharico, tigrina, somali, oromo, malgache, afrikaans, wolof, bambara, fulfulde, entre muchas otras.
- No se documenta soporte de tool calling, function calling, agentes ni vision/audio en la model card.
- Traduccion limitada a una frase o parrafo corto por llamada; el autor recomienda dividir documentos largos en frases.

## Casos de uso

- Localizacion de contenido web y aplicaciones a lenguas africanas de bajos recursos: el modelo permite generar borradores de traduccion para interfaces, articulos o avisos en yoruba, hausa, suajili o zulu partiendo de un unico modelo de 1B, lo que reduce coste frente a soluciones propietarias por idioma.
- Traduccion de documentacion tecnica y guias de usuario: al aceptar frases y parrafos cortos, encaja en pipelines que segmentan documentos y traducen oracion a oracion, con revision humana posterior.
- Investigacion en traduccion automatica de bajos recursos: el repositorio conserva checkpoints intermedios y un ensayo DPO, lo que permite reproducir y comparar el efecto del RL (GRPO) frente al SFT en un espacio linguistico amplio.
- Generacion de corpus paralelos sinteticos: util para aumentar datos de entrenamiento en lenguas con poca cobertura, siempre que se valide la calidad con hablantes nativos.
- Prototipado rapido de asistentes multilingues para ONG y administraciones: un modelo de 1B puede desplegarse en hardware modesto para traduccion de avisos sanitarios o humanitarios, con la advertencia de revision obligatoria en contextos criticos.
- Educacion y aprendizaje de lenguas: generacion de ejemplos y glosas ingles → lengua africana para materiales didacticos, dado el amplio inventario de etiquetas de idioma.
- Evaluacion comparativa de modelos pequenos en MT: sirve como referencia reproducible para medir chrF++ y AfriCOMET en FLORES+ frente a modelos mayores.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden al modelo final (`gemma-3-1b-translate-best`), no a los checkpoints de este repositorio de archivo:

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| FLORES+ devtest | chrF++ | 35,28 | 54 idiomas, decodificacion greedy |
| AfriCOMET | AfriCOMET | 0,681 | 40 idiomas |

No se han publicado resultados de benchmarks de los checkpoints `latest-m1` ni `dpo-trial` en la informacion disponible. Tampoco hay comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2-3 GB para los pesos de 1B mas overhead de activaciones y cache KV; el repo completo ocupa 16,1 GB por contener varias ramas de pesos.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB y superiores, con margen amplio.
- GPU de datacenter recomendadas para throughput: A100, H100, L40S; tambien funciona en T4 para inferencia por lotes.
- Despliegue: compatible con `transformers` (ejemplo oficial), y por herencia de Gemma 3 1B con vLLM, TGI, llama.cpp y Ollama una vez convertidos los pesos a los formatos correspondientes (no se documenta conversion en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma-3-1b-translate-rl` (este) | 1B | no disponible | Traduccion EN → 125 lenguas africanas, SFT + GRPO | other (comercial con atribucion) | Hugging Face, archivo de checkpoints |
| `BeardedMonster/gemma-3-1b-translate-best` | 1B | no disponible | Version final del mismo pipeline | other (comercial con atribucion) | Hugging Face, recomendado por el autor |
| `google/gemma-3-1b-it` | 1B | no disponible | Modelo base instructivo multilingue general | Gemma Terms of Use | Hugging Face |
| NLLB-200 (Meta) | 600M-54B | no disponible | Traduccion multilingue general (200 idiomas) | CC-BY-NC 4.0 (no comercial) | Hugging Face |

La comparativa con NLLB-200 se incluye como referencia de categoria (traduccion multilingue de codigo abierto), pero no se dispone de resultados de benchmarks comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce ingles → lengua africana; no se entrena la direccion inversa ni otros idiomas de origen.
- Veinte etiquetas de idioma no tienen datos de SFT y no pueden traducirse.
- Lenguas de muy bajos recursos como kanuri, tamasheq, dinka y los dialectos arabes producen borradores de baja calidad.
- Traduccion limitada a una frase o parrafo corto; los documentos largos deben segmentarse.
- Evaluacion exclusivamente automatica (chrF++, AfriCOMET); no hay evaluacion humana documentada.
- Riesgo de alucinacion y de errores de sentido en textos medicos, legales o de seguridad; el autor exige revision humana en esos dominios.
- Licencia `other` con atribucion obligatoria ("Translation models by Aletheia AI") y citacion del paper; ademas se aplican los Gemma Terms of Use y la Prohibited Use Policy de Google.
- Este repositorio es un archivo de checkpoints tempranos; no debe usarse en produccion. La rama `main` no contiene pesos.
- El ensayo DPO (`dpo-trial`) es experimental y no recomendado por el propio autor.
- No se documentan sesgos especificos ni datos de composicion del dataset de entrenamiento.

## Enlaces

- Repositorio de archivo: https://huggingface.co/BeardedMonster/gemma-3-1b-translate-rl
- Modelo final recomendado: https://huggingface.co/BeardedMonster/gemma-3-1b-translate-best
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Paper: en preparacion (no disponible URL en la informacion proporcionada)
