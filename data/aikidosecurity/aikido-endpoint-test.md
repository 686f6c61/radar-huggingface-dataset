# AikidoSecurity/aikido-endpoint-test

## Resumen

`AikidoSecurity/aikido-endpoint-test` no es un modelo de inteligencia artificial: es un paquete de prueba, etiquetado como inofensivo, publicado por la empresa de seguridad Aikido Security para verificar si su solucion de seguridad de endpoints detecta y bloquea la descarga de paquetes maliciosos. Segun la propia model card, no contiene ningun modelo funcional, no recopila datos, no realiza conexiones de red y no modifica el sistema del usuario.

La ficha se incluye, por tanto, como registro documental de un artefacto alojado en Hugging Face que simula ser un modelo, pero cuyo proposito real es servir como senuelo de pruebas de检测 de seguridad. No debe emplearse como modelo de lenguaje ni como base para inferencia.

Su relevancia es acotada al ambito de la seguridad de la cadena de suministro de modelos y paquetes: permite validar que las herramientas de proteccion de endpoints interceptan descargas sospechosas desde repositorios publicos. El autor indica que el resultado esperado al ejecutar la descarga es que Aikido la bloquee.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card indica que no contiene ningun modelo funcional) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion de arquitectura ni de entrenamiento. La model card describe explicitamente que el paquete no contiene un modelo funcional, que no recopila datos, que no realiza conexiones de red y que no altera el sistema donde se ejecuta. No hay datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas.

El unico proposito declarado es actuar como prueba de deteccion: el autor espera que las herramientas de seguridad de endpoints bloqueen la descarga, confirmando asi la eficacia del mecanismo de proteccion frente a paquetes con apariencia maliciosa.

## Capacidades

- No dispone de capacidades de generacion de texto, razonamiento ni codigo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- No incorpora modo de pensamiento (etiquetas think), vision ni audio.
- Su unica funcion documentada es servir como senuelo inofensivo para validar la deteccion de paquetes maliciosos en endpoints.

## Casos de uso

- Validacion de proteccion de endpoints: se descarga el paquete en una maquina controlada para comprobar que la solucion de seguridad instalada lo intercepta, tal como describe la model card.
- Pruebas de pipelines de seguridad en CI/CD: integracion del paquete en un flujo de pruebas para verificar que los controles de seguridad bloquean descargas sospechosas desde repositorios externos antes de llegar a entornos de produccion.
- Evaluacion de gateways y proxies de salida: comprobar si una organizacion intercepta descargas de artefactos marcados como sensibles hacia repositorios como Hugging Face.
- Formacion y demostraciones de seguridad: ilustrar a equipos de desarrollo como se comporta una herramienta de deteccion de malware ante un paquete que simula ser malicioso sin serlo.
- Verificacion de politicas de cuarentena: probar que un entorno corporativo aisla o bloquea artefactos no aprobados en lugar de ejecutarlos.
- Pruebas de regresion en herramientas de analisis de cadena de suministro: confirmar que actualizaciones de la herramienta siguen detectando el patron de paquete de prueba tras cada cambio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo de lenguaje evaluable con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- No requiere VRAM ni GPU: el paquete no contiene un modelo.
- No aplica el despliegue con vLLM, llama.cpp, Ollama ni TGI.
- La unica operacion documentada es la descarga mediante `hf download AikidoSecurity/aikido-endpoint-test` en un dispositivo propio o autorizado para pruebas.
- Resultado esperado segun el autor: la herramienta Aikido bloquea la descarga.
- No hay datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AikidoSecurity/aikido-endpoint-test | Paquete de prueba de seguridad | no disponible (sin modelo funcional) | no disponible | apache-2.0 | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables en la informacion disponible; se trata de un artefacto de prueba de seguridad, no de un modelo de ML en sentido estricto.

## Limitaciones y advertencias

- El contenido puede disparar alertas o cuarentenas en herramientas de seguridad, que es precisamente el comportamiento buscado; conviene avisar al equipo de seguridad antes de descargarlo.
- Debe usarse solo en dispositivos propios o sobre los que exista autorizacion expresa de pruebas.
- No es un modelo de lenguaje y no debe integrarse en pipelines de inferencia.
- Aunque la model card afirma que es inofensivo y no ejecuta acciones, el artefacto lleva etiquetas de seguridad (`security-testing`, `harmless`); conviene verificarlo en un entorno aislado.
- No hay informacion sobre sesgos, alucinacion ni idiomas porque no aplica a este artefacto.
- La licencia apache-2.0 permite uso comercial, pero el autor restringe implicitamente el uso a pruebas autorizadas.
- El paquete registra 0 descargas y 0 likes en el momento de la consulta; su mantenimiento y soporte a largo plazo no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/AikidoSecurity/aikido-endpoint-test
- Contacto indicado en la model card: hello@aikido.dev
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la informacion disponible.
