# Experimentlab/README

## Resumen

El repositorio `Experimentlab/README` no contiene un modelo de IA en el sentido estricto del termino, sino la model card corporativa de Experimentlab, un laboratorio independiente de evaluacion de IA, red-teaming de seguridad y adaptacion de modelos de dominio. El artefacto publicado bajo este identificador actua como pagina de presentacion de dos productos de servicios profesionales: `Tarkbench Proof`, una auditoria de IA de alcance fijo en 10 dias con 200-300 casos adversarios y paquetes de evidencia SHA-256 orientados a DPDP y al Reglamento Europeo de IA, y `Tarkbench Fit`, un servicio de fine-tuning privado de modelos abiertos mediante QLoRA, DPO y CPT con cuantizacion a GGUF, desplegado en VPC del cliente o GPUs aisladas.

El repositorio no publica pesos, arquitectura, tokenizador ni configuracion de inferencia. No se trata por tanto de un modelo entrenado por Experimentlab, sino de un artefacto de documentacion comercial alojado en Hugging Face. Cualquier evaluacion tecnica del mismo como modelo de lenguaje carece de sentido: no hay parametros, no hay contexto definido y no hay capacidades de generacion que medir.

La relevancia de esta ficha es, por tanto, descriptiva: documenta la existencia del artefacto, sus limitaciones como objeto tecnico y los enlaces publicos que el autor declara (web corporativa, dataset de evaluacion inicial con licencia Apache-2.0 y un harness CLI en GitHub). Para desarrolladores e investigadores, la utilidad practica se limita a conocer el ecosistema de herramientas de evaluacion que el laboratorio publica por separado, no este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una model card corporativa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el servicio `Tarkbench Fit` menciona QLoRA y GGUF como parte de su oferta, no como artefacto publicado) |
| Idiomas soportados | no disponible (la model card menciona "Hinglish/multilingual safety" como ambito de evaluacion, no como capacidad del artefacto) |
| Licencia | polyform-noncommercial-1.0.0 |
| Formato de pesos | no disponible (no hay pesos publicados) |

## Arquitectura y entrenamiento

No disponible. El repositorio no describe arquitectura de red neuronal, corpus de entrenamiento, numero de tokens, ni proceso de alineacion (RLHF, DPO u otro). La unica referencia a tecnicas de entrenamiento aparece en la descripcion del servicio `Tarkbench Fit`, que menciona QLoRA, DPO y CPT como metodos que el laboratorio aplica a modelos abiertos de terceros bajo encargo, no a un modelo propio publicado.

Tampoco se documenta ningun proceso de evaluacion reproducible sobre este artefacto. El unico material evaluable declarado es el dataset `Experimentlab/tarkbench-starter-eval`, publicado por separado bajo Apache-2.0, y el harness CLI alojado en GitHub, que no forman parte de este repositorio.

## Capacidades

- El artefacto no expone capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling como modelo, aunque la model card menciona "tool-call reliability" como una de las dimensiones que el servicio `Tarkbench Proof` audita en modelos de terceros.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues propias; la mencion a Hinglish y multilingual safety se refiere al alcance de las auditorias del laboratorio.
- No incluye modo thinking, vision ni audio.
- Su unica funcion es documental: presentar la oferta de servicios y enlazar a los artefactos publicos del laboratorio.

## Casos de uso

- Consulta de la oferta de auditoria de IA: un equipo de compliance puede leer la model card para conocer el alcance de `Tarkbench Proof` (200-300 casos adversarios, evidencia SHA-256, encaje con DPDP y Reglamento Europeo de IA) antes de contactar con el laboratorio.
- Evaluacion de proveedores de fine-tuning privado: un responsable de datos puede revisar la descripcion de `Tarkbench Fit` para valorar si el despliegue en VPC del cliente y el uso de QLoRA/DPO encajan con sus requisitos de soberania del dato.
- Descubrimiento de artefactos auxiliares: el repositorio enlaza al dataset `Experimentlab/tarkbench-starter-eval` (Apache-2.0) y al harness `github.com/shreyansh001boy-tech/tarkbench`, que si son utilizables tecnicamente para construir evaluaciones propias.
- Analisis de ecosistema para agencias: una agencia de IA puede evaluar la propuesta de reventa silenciosa con margen de socio del 15-20% descrita en la model card.
- Referencia para investigacion sobre practicas de publicacion en Hugging Face: el caso sirve para estudiar como se usan repositorios de modelos para alojar documentacion comercial y que implicaciones tiene para el filtrado y la catalogacion automatica.
- Verificacion de licencia: un equipo legal puede comprobar que la licencia Polyform Noncommercial 1.0.0 impide el uso comercial del contenido del repositorio sin acuerdo, lo que condiciona cualquier reutilizacion de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni pipeline de inferencia sobre los que medir MMLU, HumanEval, GSM8K u otras metricas.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni requiere GPU para su consulta.
- No hay VRAM estimada porque no hay modelo que cargar.
- No hay GPUs recomendadas para inferencia de este artefacto.
- No cabe en GPU consumer ni profesional porque no es un modelo.
- Opciones de despliegue: ninguna; se consume como pagina web o via API de Hugging Face para descargar el README.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el artefacto no es un modelo de IA. Podria compararse con otras model cards corporativas alojadas en Hugging Face, pero la informacion proporcionada no incluye ejemplos de ese tipo ni datos objetivos de comparacion.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no puede usarse para inferencia, fine-tuning ni evaluacion de capacidades.
- La licencia Polyform Noncommercial 1.0.0 restringe el uso comercial del contenido; cualquier reutilizacion en producto o servicio requiere acuerdo con el titular.
- La model card incluye afirmaciones de marketing (precios, margenes de socio, plazos de auditoria) que no estan respaldadas por evidencia tecnica publicada en el propio repositorio.
- No se especifican idiomas soportados ni ambito geografico verificado mas alla de la mencion a India, Europa y global.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- Riesgo de confusion en catalogos automaticos: herramientas que indexan Hugging Face por `pipeline_tag` o por presencia de pesos pueden clasificar este artefacto erroneamente como modelo.
- No hay garantia de mantenimiento ni de que los enlaces externos (web, GitHub, dataset) sigan activos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Experimentlab/README
- Web del laboratorio: https://experimentlab.in
- Contacto declarado: support@experimentlab.in
- Dataset de evaluacion inicial: https://huggingface.co/datasets/Experimentlab/tarkbench-starter-eval
- Harness CLI en GitHub: https://github.com/shreyansh001boy-tech/tarkbench
- Perfil personal en GitHub: https://github.com/shreyansh001boy-tech
- Perfil de investigacion en Hugging Face: https://huggingface.co/shreyansh12183
