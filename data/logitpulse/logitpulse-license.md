# Logitpulse/logitpulse-license

## Resumen

Logitpulse/logitpulse-license no es un modelo de IA, sino un repositorio que aloja el texto de la licencia LogitPulse License 1.1, creada por Han Muyang. Su propósito es ofrecer un marco legal reutilizable para que terceros publiquen sus propios modelos bajo unas condiciones comunes de uso, atribución y restricción territorial. El repositorio contiene únicamente los ficheros de licencia (LICENSE.md y VELANDRIS-LICENSE-1.0.md) y metadatos asociados, sin pesos ni código de inferencia.

La relevancia de esta ficha es acotada: no permite evaluar capacidades de un modelo, sino que documenta un instrumento jurídico que condiciona cómo puede desplegarse cualquier modelo que lo adopte. La licencia sucede a la Velandris License 1.0 y añade una cláusula de restricción territorial (Sección 3) que prohíbe el uso, despliegue, distribución o acceso alojado en Estados Unidos y sus territorios, Centroamérica, Sudamérica y Rusia, así como para personas y empresas con base en esas regiones.

Para desarrolladores e investigadores, el interés práctico está en las obligaciones que impone: conservar la licencia y el fichero NOTICE, dar atribución, declarar modificaciones, no presentar derivados bajo el nombre del modelo original, propagar la restricción territorial a los destinatarios y aplicar geobloqueo a cualquier servicio alojado. El repositorio registra 0 descargas y 0 likes, y no dispone de pipeline, idiomas ni arquitectura declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de licencia, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LogitPulse License 1.1 (identificador `logitpulse`, campo `license: other`) |
| Formato de pesos | no disponible (sin pesos; solo ficheros LICENSE.md y VELANDRIS-LICENSE-1.0.md) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado, sino un documento legal versionado. La "arquitectura" en este contexto es la estructura de la licencia: secciones de permisos, restricciones territoriales, obligaciones del usuario, restricciones de uso (actividades ilegales, armas y malware, acoso y vigilancia, fraude y desinformación, daño a menores, decisiones automatizadas sobre personas sin revisión) y una cláusula de honestidad que impide comercializar un modelo como "honesto" o "factual" tras eliminar deliberadamente su comportamiento de honestidad.

El historial de versiones documentado indica que la versión 1.1 sucede a la Velandris License 1.0, cuyo texto se conserva sin cambios en VELANDRIS-LICENSE-1.0.md para obras publicadas bajo esa versión anterior. La licencia se ofrece como plantilla reutilizable: el usuario copia LICENSE.md en su repositorio sin modificar, añade un NOTICE con nombre del modelo, licenciante, atribución, jurisdicción aplicable (por defecto Hong Kong SAR) y componentes de terceros, y declara en el YAML de la model card `license: other`, `license_name: logitpulse` y el enlace a la licencia.

## Capacidades

- No es un modelo de IA: no genera texto, no razona, no ejecuta código ni procesa imágenes.
- Actúa como plantilla legal reutilizable para licenciar modelos de terceros bajo condiciones homogéneas.
- Define permisos explícitos: uso, modificación, fusión, fine-tuning y redistribución, incluido uso comercial, fuera de los Territorios Restringidos.
- Impone obligaciones de atribución, conservación de la licencia y del NOTICE, y divulgación de modificaciones.
- Exige propagación de la restricción territorial a toda redistribución y geobloqueo de servicios alojados.
- Incorpora una cláusula de honestidad sobre el marketing de modelos.
- No incluye tool calling, soporte de agentes, capacidades multilingües ni modos de razonamiento, por no ser un modelo.

## Casos de uso

- Publicación de un modelo open source con licencia propia: un equipo copia LICENSE.md en su repositorio, redacta el NOTICE con su nombre y jurisdicción, y declara los metadatos YAML indicados para que Hugging Face muestre la licencia correctamente.
- Auditoría legal previa a producción: un departamento jurídico revisa la Sección 3 para determinar si su base de usuarios o su infraestructura alojada cae en los Territorios Restringidos y, en su caso, descarta el modelo o implementa geobloqueo.
- Cumplimiento en plataformas de distribución: el mantenedor de un hub verifica que los derivados conservan LICENSE y NOTICE y que no se presentan bajo el nombre del modelo original.
- Diseño de un servicio alojado (API o demo): el operador debe aplicar restricciones geográficas de acceso para cumplir con la propagación de la restricción territorial exigida por la licencia.
- Revisión de compatibilidad con componentes de terceros: la licencia aclara que la restricción territorial no se aplica a componentes con licencias propias, como modelos base Apache-2.0, lo que simplifica la composición de stacks.
- Documentación de gobernanza interna: el equipo registra en su catálogo de modelos la jurisdicción aplicable y las obligaciones derivadas para cada modelo licenciado bajo LogitPulse.
- Formación interna: el texto sirve como ejemplo de cláusulas de restricción territorial y honestidad en cursos sobre licenciamiento de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no hay pesos ni motor de inferencia).
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput: no aplica.

## Comparativa con modelos similares

| Licencia | Permite uso comercial | Restriccion territorial | Requiere NOTICE y atribucion | Cláusula de honestidad | Uso extendido |
|---|---|---|---|---|---|
| LogitPulse License 1.1 | Sí, fuera de Territorios Restringidos | Sí (EE. UU. y territorios, Centroamérica, Sudamérica, Rusia) | Sí | Sí | Creada en 2026 por Han Muyang |
| Apache 2.0 | Sí, sin restricción geográfica | No | Sí (NOTICE) | No | Muy extendida |
| MIT | Sí, sin restricción geográfica | No | Sí (aviso de copyright) | No | Muy extendida |
| Llama Community License | Sí, con condiciones y umbral de usuarios | No | Sí | No | Amplia en el ecosistema Meta |

La comparativa se limita al plano legal porque el repositorio no ofrece un modelo con parámetros, contexto o rendimiento comparables.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no puede evaluarse en MMLU, HumanEval, GSM8K ni ninguna otra prueba de capacidad.
- La restricción territorial de la Sección 3 puede impedir el uso comercial o el despliegue en regiones amplias (EE. UU. y territorios, Centroamérica, Sudamérica y Rusia), lo que afecta a buena parte del mercado de IA.
- La licencia exige geobloqueo de servicios alojados, lo que añade complejidad técnica y de cumplimiento a cualquier producto construido sobre un modelo que la adopte.
- El propio texto advierte que no constituye asesoramiento legal y recomienda revisión jurídica antes de un uso comercial.
- La cláusula de honestidad introduce una obligación de marketing difusa, cuya interpretación y exigibilidad pueden ser discutibles.
- El repositorio registra 0 descargas y 0 likes, y no declara idiomas ni pipeline: la adopción real de la licencia es desconocida.
- La fecha de creación indicada (2026-12-12) es posterior a la fecha actual de referencia habitual, lo que conviene verificar antes de citarla en documentación de producción.
- No se especifican mecanismos de resolución de conflictos ni de cumplimiento más allá de la jurisdicción por defecto (Hong Kong SAR).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Logitpulse/logitpulse-license
- Texto completo de la licencia: https://huggingface.co/Logitpulse/logitpulse-license/blob/main/LICENSE.md
- Repositorio fuente en GitHub: https://github.com/hanmuyang1-collab/logitpulse-license
