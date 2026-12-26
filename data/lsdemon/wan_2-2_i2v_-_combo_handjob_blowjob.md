# Lsdemon/WAN_2.2_I2V_-_Combo_Handjob_Blowjob

## Resumen

Repositorio de pesos de un LoRA (o adaptador equivalente) para el modelo de generacion de video imagen-a-video WAN 2.2, publicado originalmente en Civitai por el usuario TwoMoreLurker y espejado en Hugging Face por Lsdemon. El repositorio no contiene pesos base propios: aloja dos versiones del adaptador (HIGH V1 y LOW v1) destinadas a modificar el comportamiento del modelo WAN 2.2 I2V en contenido para adultos, segun indican el titulo, las etiquetas y el aviso not-for-all-ages.

No se dispone de informacion tecnica sobre arquitectura, numero de parametros, contexto, cuantizaciones ni datos de entrenamiento: la model card solo enumera versiones y enlaces. El pipeline no esta declarado y no hay licencia explicita en la ficha de Hugging Face. El interes de esta entrada, mas que tecnico, es documental: es un ejemplo de espejo automatizado de artefactos de Civitai en el Hub, con restricciones de contenido y de licencia que un equipo de desarrollo debe evaluar antes de cualquier uso.

Dado el estado del repositorio (0 descargas, 0 likes, creado y actualizado en la misma fecha, con enlaces a una cuenta distinta de la que aparece en la model card), conviene tratarlo como material no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador sobre WAN 2.2 I2V; arquitectura base no descrita) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (se mencionan subcarpetas HIGH_V1 y LOW_v1; formato no especificado) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del adaptador ni sobre el modelo base WAN 2.2 I2V en la documentacion proporcionada. El titulo y la nomenclatura (I2V, versiones HIGH y LOW) indican un adaptador aplicado a un modelo de generacion de video condicionado por imagen, aunque no se detalla si se trata de LoRA, LoCon o un fine-tune completo.

Tampoco se documentan datos de entrenamiento, numero de tokens o fotogramas, composicion del dataset, ni uso de RLHF, DPO o tecnicas de alineacion. La model card se limita a listar las dos versiones incluidas y sus enlaces a Civitai.

## Capacidades

- Generacion de video imagen-a-video (I2V) mediada por el modelo base WAN 2.2, segun el titulo del repositorio.
- Contenido para adultos de caracter explicito: el nombre del repositorio indica la tematica concreta.
- Dos variantes del adaptador: HIGH V1 y LOW v1.
- Idioma de las etiquetas: ingles (en).
- No hay informacion sobre tool calling, agentes, razonamiento, codigo, matematicas, vision ni audio.

## Casos de uso

- Investigacion sobre artefactos publicados en Civitai y su distribucion en el Hub: permite estudiar como se replican modelos de la plataforma en Hugging Face y que metadatos se conservan.
- Evaluacion de gobernanza de contenido: util como caso practico para disenar politicas de filtrado de repositorios con etiquetas not-for-all-ages en un Hub interno.
- Auditoria de licencias: ejemplo de repositorio sin licencia declarada, util para probar herramientas que detectan ausencia de metadatos legales.
- Pruebas de trazabilidad de espejos: los enlaces apuntan a una cuenta distinta de la indicada en la model card, lo que sirve para validar procedimientos de verificacion de origen.
- Desarrollo de filtros de seguridad en pipelines de descarga de modelos: el nombre y las etiquetas permiten entrenar o validar clasificadores de contenido sensible.
- Archivo y documentacion tecnica: registro de versiones (HIGH V1, LOW v1) con fecha de creacion y actualizacion, util para estudios longitudinales de la oferta de adaptadores en el ecosistema.
- No se recomienda su uso para aplicaciones de produccion, comerciales o de cara al publico mientras no se aclaren licencia, origen y contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no conocerse el tamano del adaptador ni el del modelo base, no puede estimarse.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se documenta soporte en vLLM, llama.cpp, Ollama, TGI ni en frameworks de difusion/video.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lsdemon/WAN_2.2_I2V_-_Combo_Handjob_Blowjob | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otros adaptadores I2V de Civitai espejados en el Hub | no disponible | no disponible | no disponible | no disponible | no disponible |
| WAN 2.2 I2V base | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido sexual explicito para adultos; la ficha esta marcada como not-for-all-ages y no es apta para entornos laborales ni publicos.
- Licencia no declarada: la ausencia de licencia impide asumir permisos de uso comercial, redistribucion o modificacion.
- Propiedad intelectual y consentimiento: el contenido generado con este tipo de adaptadores puede plantear problemas legales y eticos segun la jurisdiccion.
- Riesgo de alucinacion y artefactos visuales en video generado: no hay informacion sobre calidad, consistencia temporal ni evaluaciones humanas.
- El repositorio mezcla autores en sus enlaces (Lsdemon en el ID, UnifiedHorusRA en los enlaces internos y TwoMoreLurker en la model card), lo que dificulta verificar el origen.
- Sin evidencias de revision, pruebas ni mantenimiento: creado y actualizado en la misma fecha, con 0 descargas y 0 likes.
- Idiomas: la etiqueta declara solo ingles; no hay informacion sobre otros idiomas.
- No hay datos de hardware, por lo que el coste de despliegue es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/Lsdemon/WAN_2.2_I2V_-_Combo_Handjob_Blowjob
- Carpeta HIGH V1: https://huggingface.co/UnifiedHorusRA/WAN_2.2_I2V_-_Combo_Handjob_Blowjob/tree/main/HIGH_V1
- Carpeta LOW v1: https://huggingface.co/UnifiedHorusRA/WAN_2.2_I2V_-_Combo_Handjob_Blowjob/tree/main/LOW_v1
- Pagina en Civitai: https://civitai.com/models/1899045
- Version HIGH V1 en Civitai: https://civitai.com/models/1899045?modelVersionId=2149593
- Version LOW v1 en Civitai: https://civitai.com/models/1899045?modelVersionId=2149614
- Perfil del creador en Civitai: https://civitai.com/user/TwoMoreLurker
