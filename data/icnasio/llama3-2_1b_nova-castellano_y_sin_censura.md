# Icnasio/Llama3.2_1b_NOVA-Castellano_y_Sin_Censura

## Resumen

Llama3.2_1b_NOVA-Castellano_y_Sin_Censura es un ajuste fino (fine-tune) del modelo base meta-llama/Llama-3.2-1B, publicado por el usuario Icnasio en Hugging Face. Se distribuye en formato GGUF y esta orientado a su ejecucion mediante llama.cpp y koboldcpp, con especial enfasis en la generacion de texto conversacional en castellano y en la eliminacion de filtros de contenido (la etiqueta not-for-all-audiences lo indica explicitamente).

El modelo cuenta con 1.235.814.432 parametros (aproximadamente 1,2 mil millones) y un tamano de repositorio de 0,8 GB, lo que lo situa en la categoria de modelos ultraligeros capaces de ejecutarse en dispositivos con tan solo 3 GB de RAM, segun afirma el autor. Esta pensado para escenarios de roleplay, narrativa creativa y generacion de texto en espanol, y hereda la arquitectura transformer del Llama 3.2 de 1B de Meta.

Su relevancia actual radica en su caracter de modelo comunitario sin censura, cuantizado con imatrix y compatible con endpoints, lo que facilita su despliegue en entornos de bajos recursos. No obstante, la ausencia de benchmarks publicados y de documentacion tecnica detallada limita su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de meta-llama/Llama-3.2-1B) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizacion con imatrix; niveles concretos no disponibles) |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint meta-llama/Llama-3.2-1B de Meta, que emplea una arquitectura transformer densa con aproximadamente 1,2 mil millones de parametros. La informacion disponible no detalla el proceso de ajuste: no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documenta si se modifico la longitud de contexto original del modelo base.

La unica innovacion tecnica explicitamente mencionada en la model card es el uso de cuantizacion con imatrix (importancia matricial) para generar los pesos GGUF, una tecnica que busca preservar mejor la calidad del modelo al reducir la precision numerica. El autor tambien menciona la compatibilidad con endpoints y con el ecosistema koboldcpp, incluyendo instrucciones para su ejecucion en Android via Termux. No hay informacion sobre tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Roleplay e interpretacion de personajes, con capacidad declarada para asumir personalidades y mantener tramas.
- Escritura creativa: narrativa, ficcion, guiones y desarrollo de personajes.
- Redaccion de ensayos, articulos y documentos academicos (borradores y resumenes).
- Traduccion y localizacion entre espanol e ingles.
- Simulacion de escenarios hipoteticos y debates.
- Generacion sin censura de contenido (la model card indica ausencia de restricciones tematicas significativas).
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Roleplay y juegos narrativos: el modelo esta explicitamente disenado para asumir personalidades y mantener interacciones dinamicas, lo que lo hace adecuado para motores de roleplay en local con koboldcpp o llama.cpp, incluso en dispositivos de 3 GB de RAM.
- Escritura creativa en espanol: generacion de ficcion, guiones y universos narrativos, aprovechando su ajuste al castellano y su flexibilidad tematica.
- Ejecucion en dispositivos de bajos recursos: su tamano de 0,8 GB en GGUF permite desplegarlo en smartphones Android via Termux, tablets o equipos con poca RAM, segun las instrucciones del autor.
- Prototipado rapido de chatbots conversacionales: al ser compatible con endpoints, puede integrarse en pruebas de concepto de asistentes conversacionales en espanol sin infraestructura GPU.
- Traduccion y localizacion de textos: adaptacion de contenido entre espanol e ingles en flujos de trabajo ligeros.
- Generacion de borradores academicos: produccion de resumenes y borradores para documentos, con la advertencia de que requiere revision humana por el riesgo de alucinacion propio de un modelo de 1B.
- Experimentacion en investigacion sobre modelos sin censura: util para estudiar el comportamiento de modelos ajustados para eliminar filtros de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 3 GB de RAM como minimo segun el autor (para cuantizaciones GGUF de baja precision); el repositorio ocupa 0,8 GB.
- GPU recomendadas: no se especifican; por su tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 3-4 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp, koboldcpp (incluido Koboldcpp Colab y Android via Termux), y cualquier runtime compatible con GGUF; la model card menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama3.2_1b_NOVA-Castellano_y_Sin_Censura | 1,2B | No disponible | Apache 2.0 | GGUF | Fine-tune sin censura en espanol |
| meta-llama/Llama-3.2-1B | 1,2B | 128K (segun Meta) | Llama 3.2 Community License | Safetensors | Modelo base oficial |
| Qwen2.5-1.5B | 1,5B | 32K | Apache 2.0 | Safetensors/GGUF | Alternativa multilingue de tamano similar |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms of Use | Safetensors/GGUF | Alternativa de Google, mayor tamano |

La comparativa se basa en caracteristicas generales conocidas de los modelos citados; no hay datos de rendimiento del modelo evaluado para comparar objetivamente.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado por su tamano reducido (1,2B parametros); no es adecuado para tareas que requieran precision factual sin verificacion.
- La model card declara ausencia de censura y la etiqueta not-for-all-audiences advierte de contenido potencialmente inapropiado; el uso responsable recae en el usuario.
- No hay benchmarks publicados que respalden las capacidades declaradas.
- La longitud de contexto no esta documentada; se desconoce si se mantiene la del modelo base.
- El soporte multilingue se limita a espanol e ingles segun los metadatos.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Llama-3.2-1B, cuyos terminos de licencia originales pueden imponer restricciones adicionales; conviene verificar la compatibilidad para uso comercial.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.
- La fecha de creacion indicada (2026-12-20) es posterior a la fecha actual, lo que sugiere posibles inconsistencias en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Icnasio/Llama3.2_1b_NOVA-Castellano_y_Sin_Censura
- Pagina en Dataloop: https://dataloop.ai/library/model/novaciano_llama32_1b_nova-castellano_y_sin_censura/
- Koboldcpp Colab: https://colab.research.google.com/github/LostRuins/koboldcpp/blob/concedo/colab.ipynb#scrollTo=uJS9i_Dltv8Y
- Guia de koboldcpp en Android via Termux: https://www.reddit.com/r/KoboldAI/comments/14uxmsn/guide_how_install_koboldcpp_in_android_via_termux/
- Repositorio koboldcpp: https://github.com/LostRuins/koboldcpp/releases
- Termux (F-Droid): https://f-droid.org/repo/com.termux_1020.apk
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
